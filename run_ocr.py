"""YomiToku を使った日本語文書画像の OCR・レイアウト解析プログラム"""

import argparse
import sys
from pathlib import Path

import cv2
from yomitoku import DocumentAnalyzer
from yomitoku.data.functions import load_pdf


def detect_device() -> str:
    """利用可能なデバイスを自動検出する"""
    import torch

    if torch.cuda.is_available():
        return "cuda"
    if torch.backends.mps.is_available():
        return "mps"
    return "cpu"


def analyze_image(
    input_path: str,
    output_dir: str = "output",
    fmt: str = "md",
    device: str | None = None,
    visualize: bool = True,
    lite: bool = False,
    ignore_ruby: bool = False,
):
    """画像またはPDFを解析して結果を出力する"""

    input_path = Path(input_path)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    if not input_path.exists():
        print(f"エラー: 入力ファイルが見つかりません: {input_path}")
        sys.exit(1)

    if device is None:
        device = detect_device()
    print(f"使用デバイス: {device}")
    if lite:
        print("軽量モデル（Lite）を使用します")

    # DocumentAnalyzer の初期化
    configs = {}
    if lite:
        configs = {
            "text_detector": {"model_name": "text_detector_lite"},
            "text_recognizer": {"model_name": "text_recognizer_lite"},
        }

    analyzer = DocumentAnalyzer(
        visualize=visualize,
        device=device,
        configs=configs,
        ignore_meta=ignore_ruby,
    )

    # 入力ファイルの読み込み
    suffix = input_path.suffix.lower()
    if suffix == ".pdf":
        imgs = load_pdf(str(input_path))
        print(f"PDF読み込み完了: {len(imgs)} ページ")
    elif suffix in (".jpg", ".jpeg", ".png", ".tiff", ".tif", ".bmp"):
        img = cv2.imread(str(input_path))
        if img is None:
            print(f"エラー: 画像を読み込めません: {input_path}")
            sys.exit(1)
        imgs = [img]
        print(f"画像読み込み完了: {input_path.name}")
    else:
        print(f"エラー: 未対応のファイル形式です: {suffix}")
        sys.exit(1)

    stem = input_path.stem

    # ページごとに解析
    for i, img in enumerate(imgs):
        page_suffix = f"_p{i}" if len(imgs) > 1 else ""
        print(f"\n--- ページ {i + 1}/{len(imgs)} 解析中 ---")

        results, ocr_vis, layout_vis = analyzer(img)

        # 指定形式で出力
        out_base = output_dir / f"{stem}{page_suffix}"

        if fmt == "md":
            out_file = f"{out_base}.md"
            results.to_markdown(out_file, img=img)
        elif fmt == "html":
            out_file = f"{out_base}.html"
            results.to_html(out_file, img=img)
        elif fmt == "json":
            out_file = f"{out_base}.json"
            results.to_json(out_file)
        elif fmt == "csv":
            out_file = f"{out_base}.csv"
            results.to_csv(out_file)
        else:
            out_file = f"{out_base}.json"
            results.to_json(out_file)

        print(f"解析結果を保存: {out_file}")

        # 可視化結果の保存
        if visualize and ocr_vis is not None:
            ocr_vis_path = str(output_dir / f"{stem}{page_suffix}_ocr_vis.jpg")
            cv2.imwrite(ocr_vis_path, ocr_vis)
            print(f"OCR可視化を保存: {ocr_vis_path}")

        if visualize and layout_vis is not None:
            layout_vis_path = str(output_dir / f"{stem}{page_suffix}_layout_vis.jpg")
            cv2.imwrite(layout_vis_path, layout_vis)
            print(f"レイアウト可視化を保存: {layout_vis_path}")

    print(f"\n完了! 結果は {output_dir}/ に保存されました。")


def main():
    parser = argparse.ArgumentParser(
        description="YomiToku 日本語文書画像 OCR・レイアウト解析"
    )
    parser.add_argument("input", help="入力ファイルパス（画像またはPDF）")
    parser.add_argument(
        "-f",
        "--format",
        default="md",
        choices=["md", "html", "json", "csv"],
        help="出力形式 (デフォルト: md)",
    )
    parser.add_argument(
        "-o", "--output", default="output", help="出力ディレクトリ (デフォルト: output)"
    )
    parser.add_argument(
        "-d",
        "--device",
        default=None,
        choices=["cuda", "cpu", "mps"],
        help="実行デバイス (デフォルト: 自動検出)",
    )
    parser.add_argument(
        "--lite", action="store_true", help="軽量モデルを使用（CPU推論向け）"
    )
    parser.add_argument(
        "--no-vis", action="store_true", help="可視化結果を出力しない"
    )
    parser.add_argument(
        "--ignore-ruby", action="store_true", help="ルビ（振り仮名）を除外"
    )

    args = parser.parse_args()

    analyze_image(
        input_path=args.input,
        output_dir=args.output,
        fmt=args.format,
        device=args.device,
        visualize=not args.no_vis,
        lite=args.lite,
        ignore_ruby=args.ignore_ruby,
    )


if __name__ == "__main__":
    main()
