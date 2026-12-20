import unittest
from fractions import Fraction
from math import factorial
from ordenes import formas, distribucion

class TestOrdenes(unittest.TestCase):
    def test_ramas_simetria(self):
        r=((1,2),(1,3))
        f=formas(3,r)
        self.assertEqual(len(f),3)
        self.assertEqual(set(f.values()),{2})
        self.assertEqual(set(distribucion(3,r,Fraction(3,5)).values()),{Fraction(1,5)})
    def test_cadena(self):
        f=formas(3,((1,2),(1,3),(2,3)))
        self.assertEqual(len(f),6)
        self.assertEqual(set(f.values()),{1})
    def test_anticadena(self):
        f=formas(4,())
        self.assertEqual(f,{frozenset():factorial(4)})
    def test_reetiquetar_conserva_orbita(self):
        self.assertEqual(formas(3,((1,2),(1,3))),formas(3,((3,1),(3,2))))
    def test_masa_exacta(self):
        r=((1,2),(1,3),(2,4),(3,4),(1,4))
        for q in (Fraction(0),Fraction(7,13),Fraction(1)):
            self.assertEqual(sum(distribucion(4,r,q).values()),q)
    def test_orbita_estabilizador(self):
        f=formas(4,((1,2),(1,3),(2,4),(3,4),(1,4)))
        self.assertEqual(len(f),12)
        self.assertEqual(set(f.values()),{2})
        self.assertEqual(len(f)*next(iter(f.values())),factorial(4))
    def test_relacion_no_transitiva(self):
        with self.assertRaises(ValueError):
            formas(3,((1,2),(2,3)))
    def test_reflexividad_y_dominio(self):
        for r in (((1,1),),((0,2),),((1,4),)):
            with self.assertRaises(ValueError): formas(3,r)
    def test_masa_y_tamano_invalidos(self):
        for q in (-1,2):
            with self.assertRaises(ValueError): distribucion(3,(),q)
        with self.assertRaises(ValueError): formas(8,())

if __name__ == "__main__":
    unittest.main()
