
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
            agregar_tarea(self.tareas, " ")

    def test_completar_tarea(self):
        agregar_tarea(self.tareas, "Practicar")
        self.assertTrue(completar_tarea(self.tareas, 1))
        self.assertTrue(self.tareas[0]["completada"])

    def test_eliminar_tarea(self):
        agregar_tarea(self.tareas, "Eliminarme")
        self.assertTrue(eliminar_tarea(self.tareas, 1))
        self.assertEqual(self.tareas, [])

    def test_agregar_varias_tareas_incrementa_id(self):
        agregar_tarea(self.tareas, "Primera tarea")
        segunda = agregar_tarea(self.tareas, "Segunda tarea")
        self.assertEqual(segunda["id"], 2)
        self.assertEqual(len(self.tareas), 2)

    def test_completar_tarea_inexistente(self):
        resultado = completar_tarea(self.tareas, 99)
        self.assertFalse(resultado)


if __name__ == "__main__":
    unittest.main()
