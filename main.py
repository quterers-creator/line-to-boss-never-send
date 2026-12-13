import os,pathlib as p;d=p.Path(os.getenv("MAKEFUN_OUTPUT_DIR","/output"));d.mkdir(parents=True,exist_ok=True)
(d/"entry.txt").write_text("You begged for brutal honesty in the 'anonymous' survey, then spent Monday's standup hunting who wrote the honest one.",encoding="utf-8")
