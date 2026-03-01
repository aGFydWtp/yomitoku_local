# yomitoku-local

YomiToku を使った日本語文書画像の OCR・レイアウト解析ツール。
画像や PDF から文字を認識し、Markdown / HTML / JSON / CSV 形式で出力する。

## 前提条件

- macOS (Apple Silicon) / Linux / Windows
- Python 3.12 以上
- uv (パッケージマネージャ)
- GPU (CUDA / MPS) 推奨。CPU でも動作するが処理速度は遅くなる

## セットアップ

```bash
cd yomitoku_local

# 仮想環境の作成（初回のみ）
uv venv --python 3.12

# 依存パッケージのインストール（初回のみ）
uv sync
```

## ディレクトリ構成

```
yomitoku_local/
  run_ocr.py               ... OCR 実行プログラム（メイン）
  create_sample_image.py   ... テスト用サンプル画像の生成
  input/                   ... 解析対象のファイルを置くディレクトリ
  output/                  ... 解析結果の出力先
  pyproject.toml           ... プロジェクト設定
```

## 使い方

### 基本的な実行

input ディレクトリに解析したい画像または PDF を配置し、以下のコマンドを実行する。

```bash
# 画像を OCR して Markdown で出力
uv run python run_ocr.py input/sample.png -f md -o output

# PDF を OCR して Markdown で出力
uv run python run_ocr.py input/document.pdf -f md -o output
```

### 出力形式の指定

`-f` オプションで出力形式を切り替える。

```bash
# Markdown 出力（デフォルト）
uv run python run_ocr.py input/sample.png -f md -o output

# HTML 出力
uv run python run_ocr.py input/sample.png -f html -o output

# JSON 出力
uv run python run_ocr.py input/sample.png -f json -o output

# CSV 出力（表データ向け）
uv run python run_ocr.py input/sample.png -f csv -o output
```

### デバイスの指定

`-d` オプションで実行デバイスを指定する。省略した場合は自動検出される。

```bash
# Apple Silicon (MPS) で実行
uv run python run_ocr.py input/sample.png -f md -d mps -o output

# NVIDIA GPU (CUDA) で実行
uv run python run_ocr.py input/sample.png -f md -d cuda -o output

# CPU で実行
uv run python run_ocr.py input/sample.png -f md -d cpu -o output
```

### 軽量モデルの使用

CPU 推論時はモデルサイズの小さい Lite モデルが利用できる。

```bash
uv run python run_ocr.py input/sample.png -f md -d cpu --lite -o output
```

### その他のオプション

```bash
# 可視化画像を出力しない
uv run python run_ocr.py input/sample.png -f md --no-vis -o output

# ルビ（振り仮名）を除外する
uv run python run_ocr.py input/sample.png -f md --ignore-ruby -o output
```

### オプション一覧

| オプション | 説明 | デフォルト |
|-----------|------|-----------|
| `input` | 入力ファイルパス（画像または PDF） | 必須 |
| `-f`, `--format` | 出力形式（md / html / json / csv） | md |
| `-o`, `--output` | 出力ディレクトリ | output |
| `-d`, `--device` | 実行デバイス（cuda / cpu / mps） | 自動検出 |
| `--lite` | 軽量モデルを使用（CPU 推論向け） | 無効 |
| `--no-vis` | 可視化結果を出力しない | 無効 |
| `--ignore-ruby` | ルビ（振り仮名）を除外 | 無効 |

### ヘルプの表示

```bash
uv run python run_ocr.py --help
```

## 出力ファイル

解析を実行すると、output ディレクトリに以下のファイルが生成される。

| ファイル | 内容 |
|---------|------|
| `{入力ファイル名}.md` 等 | 指定形式の解析結果 |
| `{入力ファイル名}_ocr_vis.jpg` | OCR 認識結果の可視化画像 |
| `{入力ファイル名}_layout_vis.jpg` | レイアウト解析結果の可視化画像 |

複数ページの PDF の場合、ファイル名に `_p0`, `_p1` のようなページ番号が付与される。

## テスト用サンプル画像の生成

動作確認用の日本語テスト画像を生成できる。

```bash
uv run python create_sample_image.py
```

input/sample.png にサンプル画像が生成される。

## 対応ファイル形式

入力: PNG, JPEG, TIFF, BMP, PDF

## デバイス別の処理速度の目安

| デバイス | 速度 |
|---------|------|
| CUDA (NVIDIA GPU) | 最速 |
| MPS (Apple Silicon) | 高速 |
| CPU | 低速（Lite モデル推奨） |

## 参考

- YomiToku GitHub: https://github.com/kotaro-kinoshita/yomitoku
- YomiToku ドキュメント: https://kotaro-kinoshita.github.io/yomitoku/en/
