import os

# The poem: sixteen lines about the last message that never got sent,
# kept in Drafts and reread instead of delivered.
ENTRY = """It lives in Drafts, that grey little country
where nothing is ever quite said.
I typed: come home, the kettle is still warm —
then watched the cursor blink instead.

Your name still sits at the top of the screen,
a porch light burning through the rain.
Every saved word is a chair pulled out
for someone who never came.

I have read it on trains, in queues, at 3 a.m.,
the way you tongue a loosened tooth —
not to send it. Just to prove
it still hurts in the shape of the truth.

So here it stays, unsent and exact,
the truest thing I own:
a door I built, and locked, and loved,
and never let you through."""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
