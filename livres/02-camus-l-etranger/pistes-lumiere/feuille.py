"""Feuille de contrôle du personnage : la même silhouette, de dos et de profil."""
from base import *
from base import _passant, _face
import cv2
s = fond(J3)+p('M0 900H1080V1400H0Z', J4)
s += au(160, 620, 4, meursault_dos(J0))+''.join(au(400+i*210, 620, 4*.92, meursault_profil(MA.JOINT+i*.13, J0)) for i in range(3))
s += ''.join(au(70+i*135, 1000, 2, filet(_passant(MA.JOINT+i*.11, c, r), J0)) for i, (c, r) in enumerate((('feutre', 0), ('foulard', 1), ('beret', 0), ('nu', 0), ('feutre', 0), ('foulard', 1), ('nu', 1))))
s += ''.join(au(150+i*200, 1320, 2, filet(_face(c), J0)) for i, c in enumerate(('feutre', 'beret', 'nu')))+''.join(au(700+i*60, 1320, .53, meursault_dos(J0) if i % 2 else meursault_profil(.4, J0)) for i in range(5))
cv2.imwrite(sys.argv[1], cv2.cvtColor(rendu(s), cv2.COLOR_RGB2BGR))
