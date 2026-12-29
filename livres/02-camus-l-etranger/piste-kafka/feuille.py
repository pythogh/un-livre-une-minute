"""Les planches sur deux feuilles, avec la phrase. python3 …/feuille.py"""
from PIL import Image, ImageDraw, ImageFont
P = ['Aujourd’hui, maman est morte.\nOu peut-être hier, je ne sais pas.', 'C’est la première phrase du livre.\nEt tout est déjà là.', 'Meursault enterre sa mère.', 'Il refuse de la voir\nune dernière fois.', 'Il fume, il boit un café au lait…\net il ne pleure pas.', 'Il va se baigner,\nretrouve Marie,', 'va voir un film comique.', 'L’épouser ? Ça lui est égal.', 'Raymond, un type louche,\nbat sa maîtresse.', 'Un dimanche, sur une plage\nécrasée de soleil,', 'il croise un Arabe, dont le roman\nne dira jamais le nom.', 'La lumière l’aveugle.\nUn couteau brille.', 'Il tire. Puis il tire encore\nquatre fois.', 'Au procès, on parle de la cigarette,\ndu café au lait, du film comique.', 'Condamné à mort.', 'Il trouve la paix, face à la tendre\nindifférence du monde.', 'Condamné pour ne pas\navoir pleuré ?']
w, h, m, e = 620, 781, 26, 92; f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 27); b = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
for k, N in enumerate((range(1, 10), range(10, 18)), 1):
    im = Image.new('RGB', (3*w+4*m, 3*(h+e)+2*m), '#f4efe6'); d = ImageDraw.Draw(im)
    for i, n in enumerate(N):
        x, y = m+i % 3*(w+m), m+i//3*(h+e); im.paste(Image.open(f'out/camus-kafka/{n:02}.jpg').resize((w, h), Image.LANCZOS), (x, y+72)); d.text((x, y+18), str(n), font=b, fill='#241e21'); d.multiline_text((x+50, y+4), P[n-1], font=f, fill='#241e21', spacing=2)
    im.save(f'out/envoi/etranger-facon-kafka-{k}.jpg', quality=90)
