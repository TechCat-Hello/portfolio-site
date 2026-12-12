from smtplib import SMTPException
from unittest.mock import patch

from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse

from .forms import ContactForm
from .models import Project

# CIでは DEBUG=False のため本番向けの設定が選択される。
# - マニフェストストレージ: collectstatic 済みでないと解決できないので素のストレージへ
# - SECURE_SSL_REDIRECT: テストクライアントのhttpリクエストが301になるので無効化
HTTP_TEST_SETTINGS = override_settings(
    SECURE_SSL_REDIRECT=False,
    STORAGES={
        'default': {
            'BACKEND': 'django.core.files.storage.FileSystemStorage',
        },
        'staticfiles': {
            'BACKEND': 'django.contrib.staticfiles.storage.StaticFilesStorage',
        },
    },
)


class ProjectModelTest(TestCase):
    """Project.save() の slug 自動生成（自作ロジック）"""

    def test_slug_is_generated_from_title_when_omitted(self):
        project = Project.objects.create(
            title='Inventory Manager',
            description='備品管理アプリ',
            image='sample.png',
        )
        self.assertEqual(project.slug, 'inventory-manager')

    def test_explicit_slug_is_not_overwritten(self):
        project = Project.objects.create(
            title='Inventory Manager',
            slug='custom-slug',
            description='備品管理アプリ',
            image='sample.png',
        )
        self.assertEqual(project.slug, 'custom-slug')


class ContactFormTest(TestCase):
    """ContactForm の入力検証"""

    def test_valid_data_passes(self):
        form = ContactForm(data={
            'name': '山田太郎',
            'email': 'taro@example.com',
            'message': 'お問い合わせ内容です。',
        })
        self.assertTrue(form.is_valid())

    def test_missing_and_malformed_fields_are_rejected(self):
        form = ContactForm(data={'name': '', 'email': 'not-an-email', 'message': ''})
        self.assertFalse(form.is_valid())
        self.assertIn('name', form.errors)
        self.assertIn('email', form.errors)
        self.assertIn('message', form.errors)


@HTTP_TEST_SETTINGS
class PageSmokeTest(TestCase):
    """主要ページがテンプレート参照切れなく表示されること"""

    def test_public_pages_return_200(self):
        for name in ('portfolio:home', 'portfolio:apps_list', 'portfolio:contact'):
            with self.subTest(url_name=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)


@HTTP_TEST_SETTINGS
class ProjectDetailTemplateTest(TestCase):
    """slug に応じて専用テンプレートへ振り分けられること"""

    def test_known_slugs_use_dedicated_templates(self):
        cases = {
            'quake-viz': 'quake_detail.html',
            'inventory-manager': 'inventory_detail.html',
            'co2-viz': 'co2_detail.html',
            'tasksync': 'tasksync_detail.html',
        }
        for slug, template_name in cases.items():
            with self.subTest(slug=slug):
                Project.objects.create(
                    title=slug,
                    slug=slug,
                    description='テスト用',
                    image='sample.png',
                )
                response = self.client.get(
                    reverse('portfolio:project_detail', args=[slug])
                )
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, template_name)

    def test_unknown_slug_returns_404(self):
        response = self.client.get(
            reverse('portfolio:project_detail', args=['does-not-exist'])
        )
        self.assertEqual(response.status_code, 404)


@HTTP_TEST_SETTINGS
@override_settings(
    EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend',
    DEFAULT_FROM_EMAIL='noreply@example.com',
    CONTACT_RECEIVER_EMAIL='owner@example.com',
)
class ContactSubmissionTest(TestCase):
    """お問い合わせ送信の成功時と、SMTP障害時のフォールバック"""

    form_data = {
        'name': '山田太郎',
        'email': 'taro@example.com',
        'message': 'お問い合わせ内容です。',
    }

    def test_valid_submission_sends_mail_to_owner(self):
        response = self.client.post(reverse('portfolio:contact'), self.form_data)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(mail.outbox), 1)
        sent = mail.outbox[0]
        self.assertEqual(sent.to, ['owner@example.com'])
        self.assertIn('山田太郎', sent.subject)
        self.assertIn('taro@example.com', sent.body)

    def test_smtp_failure_shows_error_instead_of_500(self):
        with patch(
            'portfolio.views.send_mail',
            side_effect=SMTPException('smtp is down'),
        ), self.assertLogs('portfolio.views', level='ERROR'):
            response = self.client.post(reverse('portfolio:contact'), self.form_data)

        self.assertEqual(response.status_code, 200)
        messages = [str(m) for m in response.context['messages']]
        self.assertTrue(any('送信に失敗' in m for m in messages))
