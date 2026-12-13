"""掲載プロジェクトの定義.

一覧ページ（/apps/）と各詳細ページの内容はここだけで管理します。
データベースを使わないため、DBが停止していても公開ページは表示できます。

プロジェクトを追加するときは PROJECTS にエントリを足し、
image に static/ 配下のパス、template に詳細ページのテンプレート名を指定してください。
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Project:
    """掲載プロジェクト1件."""

    slug: str
    """詳細ページのURLに使う識別子。変更するとURLが変わります。"""

    title: str
    description: tuple[str, ...]
    """一覧カードに並べる箇条書き。1要素が1項目です。"""

    image: str
    """カード画像。static/ からの相対パス。"""

    url: str
    """ソースコードの公開先。"""

    template: str
    """詳細ページのテンプレート名。"""


PROJECTS: tuple[Project, ...] = (
    Project(
        slug='tasksync',
        title='TaskSync（リアルタイムタスク管理アプリ）',
        description=(
            'Django + React + WebSocket によるリアルタイム同期型のタスク管理アプリ',
            '旧構成（Render + Supabase）から AWS（CloudFront / S3 / ALB / EC2 / RDS）へ移行して本番運用',
            'Django Channels で複数ユーザーの操作を即座に全員の画面へ反映',
            '管理者 / 一般ユーザーで操作権限を制御（管理者でも他ユーザーのタスクの編集・削除はできません）',
            'ドラッグ&ドロップでステータス変更・並び替え。'
            'サーバーの応答を待たずに画面を更新し、エラー時のみ元に戻します',
            'Slack連携でタスクの作成・更新・削除を自動通知',
            'JWT認証とトークン自動更新。WebSocketは接続直後の最初のメッセージでトークンを検証',
            '自動テストを GitHub Actions で実行',
        ),
        image='screenshots/tasksync_dashboard.png',
        url='https://github.com/TechCat-Hello/realtime-task-app',
        template='tasksync_detail.html',
    ),
    Project(
        slug='inventory-manager',
        title='Inventory Manager（備品管理アプリ）',
        description=(
            '備品の貸出・返却と履歴を管理する業務支援アプリ。1個ずつの部分返却に対応',
            '在庫数を保存せず、貸出・返却のイベントから計算する設計。過去の月の集計値が後から変わりません',
            'select_for_update() による行ロックで、同時貸出時に在庫がマイナスになることを防止',
            'ログイン後、管理者 / 一般ユーザーでダッシュボードを分岐',
            '管理者向けに月別の貸出実績・月末時点の稼働率・延滞件数の3グラフを表示',
            'CSV / Excel / PDF 出力。画面で絞り込んだ条件がそのまま出力に反映'
            '（PDFは WeasyPrint で日本語対応）',
            '自動テスト23件を、本番と同じ PostgreSQL 上で GitHub Actions が実行',
            'Docker / Supabase（PostgreSQL）/ Render',
        ),
        image='screenshots/inventory_admin_chart_flow.png',
        url='https://github.com/TechCat-Hello/inventory-app',
        template='inventory_detail.html',
    ),
    Project(
        slug='quake-viz',
        title='quake_viz（地震可視化アプリ）',
        description=(
            'USGS（米国地質調査所）のAPIから地震データを取得して可視化',
            '都道府県・年・マグニチュードによる絞り込みに対応',
            '都道府県の判定を矩形から境界ポリゴンの内外判定に置き換え、取りこぼしと隣接県の混入を解消',
            '海域の地震は「最も近い県が30km以内ならその県の沖」とする2段階の判定で対応',
            'APIが返すUTCを日本時間に統一。件数上限による取りこぼしも画面に表示',
            'Leaflet.js で震源を地図に表示。クリックで場所・発生時刻・マグニチュードをポップアップ表示',
            'CSV / Excel 出力。ファイル自体に検索条件・時刻の基準・データ出典を記録',
            '自動テスト68件を、本番と同じ PostgreSQL 上で GitHub Actions が実行',
        ),
        image='screenshots/results.png',
        url='https://github.com/TechCat-Hello/quake_viz',
        template='quake_detail.html',
    ),
    Project(
        slug='co2-viz',
        title='co2_viz（CO₂排出量可視化アプリ）',
        description=(
            'World Bank APIから国別のCO₂排出量データを取得して可視化',
            '地域別にグループ分けしたプルダウンから国を選択（主要100か国）。対象期間は1960〜2024年',
            '国ごとの排出量推移を棒グラフと一覧表で表示',
            'APIの応答をデータベースにキャッシュし、同じ国で期間を変えた再検索では外部APIを呼び出しません',
            '年の指定ミスやAPI障害時は専用のエラー画面を表示',
            'CSV / Excel 出力',
            'GitHub Actions で ruff による Lint とテストを自動実行',
            'Heroku にデプロイ',
        ),
        image='screenshots/graph_co2viz_page.png',
        url='https://github.com/TechCat-Hello/co2_viz',
        template='co2_detail.html',
    ),
)

PROJECTS_BY_SLUG: dict[str, Project] = {p.slug: p for p in PROJECTS}
