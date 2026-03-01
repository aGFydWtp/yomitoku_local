"""テスト用の日本語サンプル画像を生成するスクリプト"""

from PIL import Image, ImageDraw, ImageFont
from pathlib import Path


def create_sample_image(output_path: str = "input/sample.png"):
    width, height = 800, 600
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)

    # macOS のヒラギノフォントを使用
    font_paths = [
        "/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc",
        "/System/Library/Fonts/ヒラギノ角ゴシック W3.ttc",
        "/System/Library/Fonts/Hiragino Sans GB.ttc",
        "/Library/Fonts/Arial Unicode.ttf",
    ]

    font_large = None
    font_medium = None
    font_small = None

    for fp in font_paths:
        if Path(fp).exists():
            font_large = ImageFont.truetype(fp, 36)
            font_medium = ImageFont.truetype(fp, 24)
            font_small = ImageFont.truetype(fp, 18)
            break

    if font_large is None:
        font_large = ImageFont.load_default()
        font_medium = font_large
        font_small = font_large

    # タイトル
    draw.text((50, 30), "YomiToku テスト文書", fill="black", font=font_large)

    # 区切り線
    draw.line([(50, 80), (750, 80)], fill="gray", width=2)

    # 本文
    lines = [
        "これはYomiTokuの動作確認用サンプル画像です。",
        "日本語のOCR（光学文字認識）テストを行います。",
        "ひらがな、カタカナ、漢字の認識精度を確認します。",
    ]
    y = 100
    for line in lines:
        draw.text((50, y), line, fill="black", font=font_medium)
        y += 40

    # 表の描画
    draw.text((50, y + 20), "■ サンプル表", fill="black", font=font_medium)
    table_y = y + 60

    headers = ["項目", "値", "備考"]
    rows = [
        ["名前", "山田太郎", "テスト用"],
        ["住所", "東京都千代田区", "サンプル"],
        ["電話", "03-1234-5678", "架空番号"],
    ]

    col_widths = [150, 200, 150]
    row_height = 35
    table_x = 50

    # ヘッダー行（背景色付き）
    x = table_x
    for i, header in enumerate(headers):
        draw.rectangle(
            [x, table_y, x + col_widths[i], table_y + row_height],
            fill="#E0E0E0",
            outline="black",
        )
        draw.text((x + 10, table_y + 5), header, fill="black", font=font_small)
        x += col_widths[i]

    # データ行
    for row_idx, row in enumerate(rows):
        current_y = table_y + row_height * (row_idx + 1)
        x = table_x
        for col_idx, cell in enumerate(row):
            draw.rectangle(
                [x, current_y, x + col_widths[col_idx], current_y + row_height],
                outline="black",
            )
            draw.text((x + 10, current_y + 5), cell, fill="black", font=font_small)
            x += col_widths[col_idx]

    # フッター
    draw.text(
        (50, height - 50),
        "2026年2月28日 作成 - YomiToku OCR テスト",
        fill="gray",
        font=font_small,
    )

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    img.save(output_path)
    print(f"サンプル画像を生成しました: {output_path}")


if __name__ == "__main__":
    create_sample_image()
