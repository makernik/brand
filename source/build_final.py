from sheets2 import *
def sw(im, w): return im.resize((w, int(im.height*w/im.width)), Image.LANCZOS)
SH = paths.FIGURES
def build():
    os.makedirs(SH, exist_ok=True)
    for d in ('svg', 'png', 'small', 'favicon', 'app-icons'): os.makedirs(os.path.join(FIN, d), exist_ok=True)
    write_masters(); build_small(); build_app_icons(); build_pngs()
    out = {'final-lockup': lockup_sheet(), 'construction': construction_sheet(), 'clearspace': clearspace_sheet(), 'minsizes-screen': minsize_sheet(), 'minsizes-print': print_sheet(),
           'colours': color_sheet(), 'small-sizes': small_sheet(), 'app-icons': appicon_sheet(), 'dos-donts': dd_sheet()}
    for k, im in out.items(): im.save(f'{SH}/{k}.png')
    return out
def contact(out):
    W = 2080; cw = (W - 60)//2
    title = Image.new('RGB', (W, 60), 'white'); ImageDraw.Draw(title).text((20, 18), 'MakerNik brandmark · final master lockup package · Long Arm "<" + Space Grotesk makernik, tuning B, round i dot · contact sheet', fill=NAVY, font=F(22))
    order = [('final-lockup', 'construction'), ('clearspace', 'colours'), ('minsizes-screen', 'minsizes-print'), ('small-sizes', 'app-icons'), ('dos-donts', None)]
    rows = []
    for a, b in order:
        ia = sw(out[a], cw); rows.append(stack_h([ia, sw(out[b], cw)], 20, 'white') if b else ia)
    return stack_v([title] + rows, 16, 'white', pad=20)
if __name__ == '__main__':
    out = build(); cs = contact(out); cs.save(f'{FIN}/contact-sheet.png'); print(cs.size)
    for k, im in out.items(): print(k, im.size)
