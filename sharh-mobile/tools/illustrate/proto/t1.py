from extract import *
R=(270,520,450,715)
O=(R[0],R[1])
hair=mask(R,[(350,565)],12,keep='big')
skin=mask(R,[(385,640),(320,637),(352,700)],9)
shadow=mask(R,[(370,686)],6)
eyes=mask(R,[(372,622)],14)
mouth=mask(R,[(387,657)],12)
parts=[('skin',skin,'#F8C68C'),('shadow',shadow,'#E8A46A'),('hair',hair,'#3A2A28'),('mouth',mouth,'#8E3A3A')]
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 195" width="720" height="780"><rect width="180" height="195" fill="#9c9"/>'
for n,m,c in parts:
    d=path(m,R,O); print(n,len(d)); svg+=f'<path d="{d}" fill="{c}"/>'
open('/tmp/t1.svg','w').write(svg+'</svg>')
cv2.imwrite('/tmp/t1src.png',cv2.resize(im[R[1]:R[3],R[0]:R[2]],None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC))
