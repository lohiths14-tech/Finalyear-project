import os
import sys
import win32com.client

ppt_path = os.path.abspath("Format Research presentation.pptx")
out_img = os.path.abspath("poster_preview.png")

powerpoint = None
try:
    powerpoint = win32com.client.DispatchEx("PowerPoint.Application")
    try:
        deck = powerpoint.Presentations.Open(ppt_path, ReadOnly=1, Untitled=0, WithWindow=0)
    except Exception:
        powerpoint.Visible = 1
        deck = powerpoint.Presentations.Open(ppt_path, ReadOnly=1, Untitled=0, WithWindow=1)
    
    # 36" x 48" -> aspect ratio 3:4. Let's export at 1800 x 2400 px
    slide = deck.Slides(1)
    slide.Export(out_img, "PNG", 1800, 2400)
    deck.Close()
    print(f"Successfully exported poster preview to: {out_img}")
except Exception as ex:
    print(f"Export error: {ex}", file=sys.stderr)
    sys.exit(1)
finally:
    if powerpoint:
        try:
            powerpoint.Quit()
        except Exception:
            pass
