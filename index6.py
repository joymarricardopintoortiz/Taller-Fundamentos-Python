from rich.console import Console
from rich.table import Table

console = Console()

tabla = Table(title="Calificaciones de Alumnos")

tabla.add_column("Alumno")
tabla.add_column("Matematicas")
tabla.add_column("Ingles")
tabla.add_column("Biologia")
tabla.add_column("Promedio")

tabla.add_row("Juan", "9.0", "8.5", "9.2", "8.9")
tabla.add_row("Maria", "8.5", "9.5", "9.0", "9.0")
tabla.add_row("Pedro", "7.5", "8.0", "8.5", "8.0")

console.print(tabla)