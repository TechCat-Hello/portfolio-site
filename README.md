# ポートフォリオサイト（Django）

[![CI](https://github.com/TechCat-Hello/portfolio-site/actions/workflows/ci.yml/badge.svg)](https://github.com/TechCat-Hello/portfolio-site/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/django-5.2_LTS-092E20?logo=django&logoColor=white)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Python/Djangoで開発した**Webアプリケーションのポートフォリオサイト**です。
実務で培ったスキルである自動化ツール開発・データ可視化・業務効率化の経験も活かした**4つのプロジェクト**を掲載しています。

![ポートフォリオサイト全体](static/screenshots/portfolio_home.png)

- 🔗 **ポートフォリオサイト（本サイト）**
  - [デプロイ先（Render）](https://portfolio-site-ebvx.onrender.com)
  - [GitHub リポジトリ](https://github.com/TechCat-Hello/portfolio-site)

## 掲載プロジェクト

### 1. **TaskSync（リアルタイム同期型タスク管理アプリ）**
   - 複数ユーザーの操作を**WebSocketで即時同期**するチーム向けタスク管理アプリ
   - **Django REST Framework + Django Channels / React 19 + Material-UI** の構成
   - **JWT認証**：接続直後の最初のメッセージでトークンを検証し、認証できない接続を切断（トークンがアクセスログに残らない方式）
   - タスクのドラッグ&ドロップ並び替えを全クライアントへリアルタイム配信
   - **Slack連携**：タスクの追加・編集・完了を自動通知
   - **管理者 / 一般ユーザー**で操作権限を制御（管理者でも他ユーザーのタスクの編集・削除は不可）
   - 登録APIのレート制限、有効期限付きのパスワード再設定リンク
   - 旧構成（Render + Supabase）から**AWS（CloudFront / S3 / ALB / EC2 / RDS）へ移行**し運用中
   - 自動テストをGitHub Actionsで実行

   - GitHub: https://github.com/TechCat-Hello/realtime-task-app
   - デプロイ: https://task-sync.com

   **デモログイン情報**
   - 管理者 — ユーザー名：`admin` / パスワード：`demo789!`
   - 一般ユーザー — ユーザー名：`user1` / パスワード：`password123!`

   ※ デモ専用アカウントです。
   データは予告なくリセットされる可能性があります。

   ![TaskSyncダッシュボード](static/screenshots/tasksync_dashboard.png)

### 2. **Inventory Manager（備品管理アプリ）**
   - 備品の**貸出・返却と履歴**を管理するDjango製の業務支援アプリ
   - **1個ずつの部分返却**に対応
   - **在庫数をカラムに保存せず、貸出・返却のイベントから計算する設計**。過去の月の集計値が後から変わらない
   - `select_for_update()` による**同時貸出時の排他制御**
   - 管理者向けの3種類の月別グラフ（貸出実績 / 月末時点の稼働率 / 延滞件数）
   - **CSV / Excel / PDF** 出力（画面で絞り込んだ条件がそのまま出力に反映）
   - **自動テスト23件**を**本番と同じPostgreSQL**上でGitHub Actionsが実行

   - GitHub: https://github.com/TechCat-Hello/inventory-app
   - デプロイ: https://inventory-app-x0qh.onrender.com

   **デモログイン情報**
   - 管理ユーザー — ユーザー名：`demo_admin_user` / パスワード：`demo1234`
   - 一般ユーザー — ユーザー名：`demo_user` / パスワード：`DemoPass2025`

   ※ デモ専用アカウントです。
   データは予告なくリセットされる可能性があります。

   ![Inventory 管理者ダッシュボードの月別貸出実績グラフ](static/screenshots/inventory_admin_chart_flow.png)

### 3. **地震可視化アプリ（quake_viz）**
   - **USGS（米国地質調査所）API**を使って**地震データを可視化**
   - **都道府県・年・マグニチュードで絞り込み**可能
   - **地図上に震源を表示**し、**クリックすると場所・発生時刻・マグニチュードを表示**
   - 都道府県の判定を矩形から**境界ポリゴンの内外判定**に置き換え、取りこぼしと隣接県の混入を解消
   - 陸域はポリゴン、海域は「最も近い県が30km以内」とする2段階判定で「○○県沖」に対応
   - API由来のUTCを**日本時間に統一**し、件数上限による取りこぼしを画面に明示
   - 出力ファイルに検索条件・時刻の基準・データ出典を記録
   - **自動テスト68件**を**本番と同じPostgreSQL**上でGitHub Actionsが実行
   - **CSV / Excel** 形式での出力

   - GitHub: https://github.com/TechCat-Hello/quake_viz
   - デプロイ: https://quake-viz.onrender.com/login/ （ログイン必須）

   **デモログイン情報**
   - ユーザー名：`demo_user`
   - パスワード：`Demo2025!`

   ※ デモ専用アカウントです。
   データは予告なくリセットされる可能性があります。

   ![地震マップ画面](static/screenshots/results.png)

### 4. **CO₂排出量可視化アプリ（co2_viz）**
   - **World Bank（世界銀行）の公開データ**を使用して、**国別のCO₂排出量を可視化**するアプリ
   - **地域別にグループ分けしたプルダウン**から国を選択（主要100か国）、開始年・終了年を指定（1960〜2024年）
   - 取得したデータを一覧表と**棒グラフ（matplotlib）**で表示
   - APIの応答を**データベースにキャッシュ**し、同じ国で期間を変えた再検索では外部APIを呼び出さない
   - GitHub Actionsで **ruff によるLintとテスト**を自動実行
   - **CSV / Excel** 形式での出力

   - GitHub: https://github.com/TechCat-Hello/co2_viz
   - デプロイ: https://co2-viz-b6d8014c247d.herokuapp.com （ログイン不要）

   ![CO2排出量画面](static/screenshots/graph_co2viz_page.png)

## 本サイトの構成

| 区分 | 使用技術 |
|---|---|
| バックエンド | Python 3.13 / Django 5.2 LTS |
| フロントエンド | Bootstrap 5 / HTML / CSS |
| データベース | 開発: SQLite ／ 本番: PostgreSQL（Supabase） |
| 静的ファイル | WhiteNoise（圧縮＋ハッシュ付与） |
| 掲載内容の管理 | `portfolio/projects.py`（データベースを使わず、コードで管理） |
| デプロイ | Render（Gunicorn） |
| CI | GitHub Actions（システムチェック / 静的ファイル / テスト） |
| 依存管理 | pip-tools（`requirements.in` → `requirements.txt`） |

## セットアップ手順

```bash
# 1. クローン
git clone https://github.com/TechCat-Hello/portfolio-site.git
cd portfolio-site

# 2. 仮想環境
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. 依存関係
pip install -r requirements.txt

# 4. 環境変数（.env.example をコピーして SECRET_KEY を設定）
cp .env.example .env
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

# 5. マイグレーションと起動
python manage.py migrate
python manage.py runserver
```

`DATABASE_URL` を設定しない場合はローカルのSQLiteが使われます。
必要な環境変数は [.env.example](.env.example) を参照してください。

## テスト

```bash
python manage.py test
```

モデルのslug自動生成、お問い合わせフォームの検証とSMTP障害時のフォールバック、
主要ページの表示、slugによるテンプレート振り分けを検証しています。
`main` へのpush / プルリクエスト時にGitHub Actionsで自動実行されます。

## 依存関係の固定（Lock運用）

このプロジェクトは `pip-tools` を使って依存関係を固定しています。

- `requirements.in`: 直接依存（トップレベル依存）を管理
- `requirements.txt`: `pip-compile` で生成される固定済み依存（間接依存を含む）

`requirements.in` を更新した後は、次のコマンドで `requirements.txt` を再生成してください。

```bash
python -m piptools compile requirements.in -o requirements.txt
```

## 保有スキル（掲載プロジェクト全体）

- **言語・フレームワーク**: Python / Django / Django REST Framework / Django Channels / React / Fortran / VBA / JavaScript / HTML / CSS
- **フロントエンド**: Bootstrap 5 / Material-UI / Leaflet.js / WebSocket
- **インフラ・クラウド**: AWS（CloudFront / S3 / ALB / EC2 / RDS） / Render / Heroku / Docker / devcontainer
- **データベース**: PostgreSQL / SQLite
- **データ可視化・地図表示**: Matplotlib / GMT / ImageMagick
- **データ分析**: pandas / numpy
- **API連携**: USGS Earthquake API / World Bank API / Slack API
- **PDF・CSV・Excel出力**: WeasyPrint / Python標準モジュール / Djangoの出力機能
- **Webアプリ開発**: ユーザー認証（セッション / JWT） / CRUD処理 / ダッシュボード分岐 / 管理者機能 / 権限制御
- **テスト・CI/CD**: Pytest / Djangoテストフレームワーク / Selenium / GitHub Actions / Jenkins / テスト自動化ツール開発
- **開発環境・ツール**: VSCode / Visual Studio / Git / GitHub Actions
- **OS・CLI**: Linux / Bash
- **ドキュメント作成・整理**: Markdown / PukiWiki / 英語文献との照合表作成

## License
This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.

## 📮 Author
TechCat
GitHub: https://github.com/TechCat-Hello
