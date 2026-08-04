# Librería de Números Complejos

Librería en Python para realizar operaciones con números complejos sin usar el tipo de dato `complex` nativo de Python. Cada número complejo se representa como una tupla `(real, imaginario)`, y las operaciones disponibles incluyen suma, resta, producto, división, módulo, conjugado, conversión entre representación cartesiana y polar (en ambos sentidos), y cálculo de la fase.

## Comenzando

Estas instrucciones te permitirán obtener una copia del proyecto funcionando en tu máquina local para desarrollo y pruebas. Ver [Despliegue](#despliegue) para notas sobre cómo desplegar el proyecto en un sistema en producción.

### Prerrequisitos

Qué cosas necesitas instalar y cómo instalarlas

```
Python 3.6 o superior
```

No se requieren librerías externas, el proyecto solo usa el módulo `math` de la librería estándar de Python.

### Instalación

Una serie de ejemplos paso a paso que indican cómo obtener un entorno de desarrollo en ejecución

Clona el repositorio o descarga el archivo `complejos.py` en la carpeta de tu proyecto

```
git clone https://github.com/tu-usuario/tu-proyecto.git
```

Verifica que tienes Python 3 instalado

```
python3 --version
```

Importa la librería desde tu propio script

```
from complejos import suma, resta, multi, division, modulo, conjugado, polar, cartesiano, retornarfasennumcomplejo
```

Finaliza con un ejemplo de cómo obtener datos del sistema o usarlo con una pequeña demo

```
from complejos import suma

a = (3, -2)   # representa 3 - 2i
b = (4, 5)    # representa 4 + 5i

print(suma(a, b))   # (7, 3)
```

**Nota:** todas las funciones de esta librería reciben **dos** números complejos (`c1`, `c2`), incluso las que conceptualmente aplican a uno solo (`modulo`, `conjugado`, `polar`, `cartesiano`, `retornarfasennumcomplejo`). En esos casos, la función aplica la operación a cada uno por separado y retorna ambos resultados en una tupla.

## Ejecutando las pruebas

Explica cómo ejecutar las pruebas automatizadas de este sistema

Puedes ejecutar el archivo directamente para correr una demostración de todas las operaciones de la librería

```
python3 complejos.py
```

### Y pruebas de estilo de codificación

Explica para qué son estas pruebas y por qué

Se recomienda validar el estilo del código con `pylint` o `flake8`

```
pylint complejos.py
```

## Despliegue

Al ser una librería sin dependencias externas, basta con copiar `complejos.py` al proyecto donde se vaya a usar e importar las funciones necesarias.

## Construido con

* [Python 3](https://www.python.org/) - Lenguaje de programación usado
* [math](https://docs.python.org/3/library/math.html) - Módulo estándar usado para las conversiones polar/cartesiano y el cálculo de la fase

## Versionado

Usamos [SemVer](http://semver.org/) para el versionado. Para ver las versiones disponibles, revisa las [tags de este repositorio](https://github.com/tu-usuario/tu-proyecto/tags).

## Funciones disponibles

| Función | Descripción | Entrada | Salida |
|---|---|---|---|
| `suma(c1, c2)` | Suma dos números complejos | 2 tuplas cartesianas | tupla cartesiana |
| `resta(c1, c2)` | Resta `c2` de `c1` | 2 tuplas cartesianas | tupla cartesiana |
| `multi(c1, c2)` | Multiplica dos números complejos | 2 tuplas cartesianas | tupla cartesiana |
| `division(c1, c2)` | Divide `c1` entre `c2` | 2 tuplas cartesianas | tupla cartesiana |
| `modulo(c1, c2)` | Calcula el módulo de `c1` y el módulo de `c2` | 2 tuplas cartesianas | tupla `(modulo_c1, modulo_c2)` |
| `conjugado(c1, c2)` | Calcula el conjugado de `c1` y el de `c2` | 2 tuplas cartesianas | tupla `(conj_c1, conj_c2)` |
| `polar(c1, c2)` | Convierte `c1` y `c2` de cartesiano a polar | 2 tuplas cartesianas | tupla de tuplas polares |
| `cartesiano(c1, c2)` | Convierte `c1` y `c2` de polar a cartesiano | 2 tuplas polares | tupla de tuplas cartesianas |
| `retornarfasennumcomplejo(c1, c2)` | Calcula la fase de `c1` y la de `c2` | 2 tuplas cartesianas | tupla `(fase_c1, fase_c2)` |

## Autores

* **Oscar** - Trabajo inicial - Escuela Colombiana de Ingeniería Julio Garavito

## Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE.md](LICENSE.md) para más detalles

## Agradecimientos

* A la especificación del curs
