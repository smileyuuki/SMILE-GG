# SMILE-GG POS

シンプルなPOSレジのサンプル実装です。標準ライブラリのみで動作し、在庫カタログから商品をスキャンしてカートに追加し、合計とレシートを生成することができます。

## セットアップ
Python 3.10+ がインストールされていれば追加の依存は不要です（テスト実行には `pytest` が必要です）。

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install pytest  # テストを実行する場合のみ
```

## 使い方
サンプルカタログ（`data/products.json`）を読み込み、簡単なCLIで操作できます。

```bash
python main.py
```

利用できるコマンドは以下の通りです。

- `list` : カタログの商品一覧を表示
- `scan <sku> [qty]` : SKUと数量を指定してカートに追加
- `remove <sku> [qty]` : SKUと数量を指定してカートから削除
- `show` : カートの内容と金額を表示
- `checkout` : レシートを生成して表示（カートの中身は保持されたまま）
- `clear` : カートを空にする
- `quit` / `exit` : アプリを終了

## テスト
pytestでユニットテストを実行できます。

```bash
pytest
```

## プロジェクト構成
- `pos_app/` : コアロジック（在庫管理、カート、レシート生成、CLI）
- `data/products.json` : サンプル商品カタログ
- `tests/` : ユニットテスト
