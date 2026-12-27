"""Builds test_cases.csv (40 cases). Result/Date/Defect columns start empty: YOU fill them while testing.
Wording is generic; adjust steps to the exact labels in the app version you test."""
import csv
from pathlib import Path

# (area, title, steps, expected, priority)
C = [
 ("Install & launch","Fresh install from F-Droid","Download and install the app; open it","Installs without error; launches to the main screen","P1"),
 ("Install & launch","First-launch permission prompts","Launch for the first time; read any permission dialog","Only needed permissions requested; app usable if a permission is denied","P1"),
 ("Install & launch","Launch time (cold start)","Force-stop the app; launch it; time to usable screen","Usable in a few seconds; no crash or blank screen","P2"),
 ("Install & launch","Relaunch after force-stop keeps data","Create a note; force-stop; reopen","Note is still there","P1"),
 ("Notes","Create a new note","Tap the add/new control; type text; save","Note saved and listed with correct content","P1"),
 ("Notes","Edit an existing note","Open a note; change text; save; reopen","Changes persisted","P1"),
 ("Notes","Delete a note","Delete a note and confirm","Note removed; no crash; deletion is confirmed or undoable","P1"),
 ("Notes","Rename a note/file","Rename an existing note","New name shown; content unchanged","P2"),
 ("Notes","Empty note save","Create a note with no content; save/leave","No crash; sensible behaviour (discarded or saved empty)","P2"),
 ("Notes","Very long note (10,000+ characters)","Paste a very long text; save; reopen","Saves and opens; typing stays responsive","P2"),
 ("Notes","Special characters and emoji","Type accents, emoji and symbols; save; reopen","Characters preserved exactly","P2"),
 ("Notes","Non-English text (e.g. Telugu or Hindi)","Type text in another script; save; reopen","Text displayed and saved correctly","P2"),
 ("Notes","Autosave on leaving editor","Type text; press Back without saving","Text is kept (or user is warned)","P1"),
 ("Formats","Markdown preview renders","Write headings, bold, list, link; open preview","Formatting renders correctly","P1"),
 ("Formats","Markdown link opens","Tap a link in preview","Opens in the browser","P3"),
 ("Formats","Plain text note","Create a .txt note; edit; save","Works with no formatting applied","P2"),
 ("Formats","To-do list format","Create a to-do item; mark done","State persists; item visibly changes","P2"),
 ("Search","Search finds text in a note","Search for a word that appears in a note","Note listed","P1"),
 ("Search","Search with no match","Search for text that does not exist","Clear 'no results' state; no crash","P2"),
 ("Search","Search is case-insensitive","Search with different letter case","Same results","P3"),
 ("Files","Browse folders","Open the file browser; open a folder; go back","Navigation correct; Back works","P2"),
 ("Files","Create a folder","Create a new folder; add a note inside","Folder and note exist","P2"),
 ("Files","Note visible in a file manager","Create a note; find the file with the device file manager","File exists with the right name and content","P2"),
 ("Settings","Switch to dark theme","Settings: choose dark theme","Whole app switches; text stays readable","P2"),
 ("Settings","Change font size","Settings: increase text size","Editor text grows; layout intact","P2"),
 ("Settings","Settings persist after restart","Change a setting; force-stop; reopen","Setting still applied","P2"),
 ("Interruptions","Incoming call while editing","Type text; receive/simulate a call; return","No data loss; app resumes where left","P1"),
 ("Interruptions","Screen rotation while editing","Type text; rotate to landscape and back","Text kept; cursor and layout OK","P1"),
 ("Interruptions","Low battery / battery saver mode","Enable battery saver; use the app","Works normally; no crash","P3"),
 ("Interruptions","Network off (airplane mode)","Enable airplane mode; create and edit notes","Works fully offline","P1"),
 ("Interruptions","Switch to another app and back","Edit; press Home; use another app; return","Editor state restored","P1"),
 ("Interruptions","App killed in background","Edit; send to background; clear it from recents; reopen","Previously saved content intact","P2"),
 ("Interruptions","Notification shade / split-screen","Open notification shade during edit; try split-screen","No crash; layout adapts","P3"),
 ("Upgrade","Upgrade keeps data","Install an older version; create notes; update to the latest","Notes and settings preserved","P1"),
 ("Upgrade","Uninstall and reinstall","Uninstall; reinstall; open","Clean start (or documented restore); no crash","P2"),
 ("Usability","Back button behaviour","Use Back from each main screen","Predictable; no accidental exit with unsaved work","P2"),
 ("Usability","Touch targets and readability","Use one-handed on a small screen","Buttons reachable and labelled; text legible","P3"),
 ("Usability","Undo / redo in editor","Type, then undo and redo","Works as expected","P2"),
 ("Performance","Open a folder with many files","Open a folder holding 100+ notes","Lists within a few seconds; scrolling smooth","P3"),
 ("Stability","Rapid repeated actions","Tap save/new/delete quickly several times","No crash, duplicates or corruption","P2"),
]
cols = ["ID","Area","Title","Steps","Expected result","Priority","Result (Pass/Fail/Blocked)","Date run","Device / Android","Evidence file","Defect ID","Notes"]
out = Path(__file__).resolve().parent.parent / "docs" / "test_cases.csv"
with out.open("w", newline="") as f:
    w = csv.writer(f); w.writerow(cols)
    for i, (area, title, steps, exp, pri) in enumerate(C, 1):
        w.writerow([f"AND-{i:03d}", area, title, steps, exp, pri, "", "", "", "", "", ""])
print(f"wrote {out.name}: {len(C)} test cases")
