# Proyecto final: Adivina el número

## 1. Información general

- Universidad: Universidad Internacional del Ecuador (UIDE).
- Carrera: Ingeniería en Software – ENL.
- Estudiante: Paulo Franco Jumbo Misquero.
- Docente: Lilian Marlene Aman Ramos.
- Fecha: 13 diciembre de 2026.

## 2. Introducción

El presente proyecto consiste en el desarrollo de un juego interactivo denominado "Adivina el número", elaborado en Python.

El programa permite al usuario adivinar un número generado aleatoriamente entre 1 y 10, mediante pistas que indican si el número secreto es mayor o menor que el número ingresado.

El proyecto fue desarrollado aplicando los conocimientos básicos de programación adquiridos durante la asignatura.

## 3. Descripción del problema

Durante el aprendizaje inicial de programación pueden existir dificultades para comprender las variables, las estructuras condicionales y los ciclos repetitivos.

Como solución, se desarrolló un juego sencillo que permite aplicar estos conocimientos de manera práctica e interactiva.

## 4. Objetivo del sistema

Desarrollar un programa interactivo en Python que permita adivinar un número aleatorio, aplicando estructuras lógicas, repetitivas y validaciones de datos.

## 5. Entorno de desarrollo

- Equipo: MacBook Air.
- Sistema operativo: macOS 27.2.1.
- Lenguaje de programación: Python 3.15.2.
- Editor de código: Visual Studio Code.
- Diseño de diagramas: RAPTOR.
- Control de versiones: GitHub.
- Biblioteca utilizada: random.
- Tipo de aplicación: programa de consola.

## 6. Proceso de desarrollo

El desarrollo del proyecto se realizó mediante las siguientes etapas:

1. Identificación del problema.
2. Definición de las funcionalidades.
3. Elaboración de los diagramas de flujo.
4. Configuración del repositorio en GitHub.
5. Configuración del entorno de desarrollo.
6. Programación de la primera versión.
7. Implementación de validaciones y mejoras.
8. Pruebas y documentación final.

## 7. Funcionalidades del programa

- Generar un número aleatorio entre 1 y 10.
- Solicitar números al usuario.
- Comparar el número ingresado con el número secreto.
- Proporcionar pistas al jugador.
- Repetir el proceso hasta encontrar la respuesta correcta.
- Validar los datos ingresados.
- Contabilizar los intentos válidos.
- Mostrar los resultados al finalizar el juego.

## 8. Estructuras de programación utilizadas

| Instrucción | Funcionalidad |
|---|---|
| print() | Mostrar información. |
| input() | Solicitar datos. |
| int() | Convertir datos en números enteros. |
| random.randint() | Generar números aleatorios. |
| if | Evaluar una condición. |
| elif | Evaluar una condición adicional. |
| else | Ejecutar una alternativa. |
| while | Repetir instrucciones. |
| isdecimal() | Validar el ingreso de dígitos. |
| len() | Comprobar la longitud del dato. |

## 9. Dificultades y soluciones

Durante el desarrollo de la primera versión se presentó un error denominado ValueError, ocasionado al presionar Enter sin ingresar un número.

Para solucionar este inconveniente, se incorporaron validaciones antes de convertir los datos en números enteros.

También se implementó una condición para comprobar que los números ingresados se encuentren dentro del rango permitido.

Estas mejoras permiten que el programa continúe funcionando cuando el usuario ingresa datos incorrectos.

## 10. Validaciones implementadas

- Control de campos vacíos.
- Control del ingreso de letras.
- Control de números con punto decimal.
- Control de la longitud del dato ingresado.
- Validación del rango entre 1 y 10.
- Contabilización exclusiva de intentos válidos.

## 11. Limitaciones del sistema

El programa presenta las siguientes limitaciones:

- No dispone de interfaz gráfica.
- No incorpora niveles de dificultad.
- No establece un límite de intentos.
- No almacena resultados de partidas anteriores.
- No cuenta con una base de datos.
- No controla específicamente la interrupción del programa mediante Control C.

Estas funcionalidades podrían incorporarse en futuras versiones.

## 12. Diagramas del sistema

El repositorio contiene los diagramas correspondientes a:

- Diagrama de flujo general.
- Generación del número aleatorio.
- Comparación de números.
- Diagrama de casos de uso.
- Arquitectura del sistema.

Los diagramas permiten representar la lógica y organización del software antes de su implementación.

## 13. Instrucciones de ejecución

1. Descargar el archivo programa.py.
2. Tener instalado Python 3.
3. Abrir el archivo en Visual Studio Code.
4. Ejecutar el programa.
5. Ingresar números del 1 al 10.
6. Continuar jugando hasta adivinar el número secreto.

También puede ejecutarse desde la terminal utilizando:

    python3 programa.py

## 14. Resultados obtenidos

El desarrollo permitió obtener un programa funcional que genera números aleatorios, valida la información ingresada, proporciona pistas y muestra la cantidad de intentos realizados.

La implementación de las validaciones mejoró el funcionamiento respecto a la primera versión.

## 15. Impacto tecnológico en la sociedad

El desarrollo de programas educativos e interactivos puede contribuir al aprendizaje de la programación y al fortalecimiento del pensamiento lógico.

Aunque este proyecto es sencillo, permite comprender cómo la tecnología puede utilizarse para resolver problemas y facilitar procesos de aprendizaje.

## 16. Conclusión

La elaboración del proyecto permitió aplicar conocimientos básicos de programación y comprender la importancia de planificar, diseñar, desarrollar y comprobar el funcionamiento de un software.

Asimismo, permitió adquirir experiencia en el uso de Python, Visual Studio Code, RAPTOR y GitHub como herramientas para el desarrollo de proyectos de software.
