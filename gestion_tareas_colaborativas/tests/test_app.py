import unittest
from app import agregar_tarea, completar_tarea, eliminar_tarea

class GestionTareasTests(unittest.TestCase):
    def setUp(self):
        self.tareas = []

    def test_agregar_tarea(self):
        tarea = agregar_tarea(self.tareas, "Estudiar Git")
        self.assertEqual(tarea["id"], 1)
        self.assertEqual(tarea["titulo"], "Estudiar Git")
        self.assertFalse(tarea["completada"])

    def test_no_permite_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar_tarea(self.tareas, "  ")

    def test_completar_tarea(self):
        agregar_tarea(self.tareas, "Practicar")
        self.assertTrue(completar_tarea(self.tareas, 1))
        self.assertTrue(self.tareas[0]["completada"])

    def test_eliminar_tarea(self):
        agregar_tarea(self.tareas, "Eliminarme")
        self.assertTrue(eliminar_tarea(self.tareas, 1))
        self.assertEqual(self.tareas, [])

if __name__ == "__main__":
    unittest.main()
