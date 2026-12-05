import os

ENTRY = 'It lives in Drafts, that grey little country\nwhere nothing is ever quite said.\nI typed: come home, the kettle is still warm —\nthen watched the cursor blink instead.\n\nYour name still sits at the top of the screen,\na porch light left on in the rain.\nEvery saved word is a chair pulled out\nfor someone who never came.\n\nI have read it on trains, in queues, at 3 a.m.,\nthe way you tongue a loosened tooth —\nnot to send it. Just to prove\nit still hurts in the shape of the truth.\n\nSo here it stays, unsent and exact,\nthe truest thing I own:\na door I built, and locked, and loved,\nand never let you through.'


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
