# Limpiador de Duplicados 🧹📁

![Profesión](https://img.shields.io/badge/Profesi%C3%B3n-Arquitectos%20T%C3%A9cnicos-2e7d32?logo=micro%3Abit&logoColor=white&style=flat-square)
![Role](https://img.shields.io/badge/Role-BIM%20%26%20ConTech-007ACC?logo=bim360&style=flat-square)
![Location](https://img.shields.io/badge/Location-A%20Coru%C3%B1a%20%F0%9F%8C%8A-005B94?logo=lighthouse&logoColor=white&style=flat-square)
![Maker](https://img.shields.io/badge/Maker-Software-red?logo=makerbot&style=flat-square)
![Hardware](https://img.shields.io/badge/Hardware---grey?style=flat-square)
![Windows](https://img.shields.io/badge/Platform-Windows-0078D6?logo=windows&style=flat-square)
![Language](https://img.shields.io/badge/Language-Python-3776AB?logo=python&logoColor=white&style=flat-square)
![Stars](https://img.shields.io/github/stars/jmcaamanog/Limpiador-duplicados?style=flat-square&color=yellow&logo=github)
![License](https://img.shields.io/github/license/jmcaamanog/Limpiador-duplicados?style=flat-square&color=green)

(Arquitecto Técnico_JMC) Herramienta de escritorio desarrollada en Python para localizar y eliminar archivos duplicados de forma segura. Diseñada para profesionales que manejan grandes volúmenes de documentación y modelos, garantizando la liberación de espacio sin falsos positivos.

## 🚀 Características Principales

* **Alta Precisión (Hash MD5):** No se fía solo del nombre o la fecha. Escanea el tamaño de los archivos y realiza una comprobación de su código hash interno (MD5) para asegurar que el contenido es 100% idéntico antes de marcarlos como duplicados.
* **Interfaz Gráfica Detallada:** Muestra los resultados agrupados en una tabla interactiva (Treeview) con información clara: Nombre, formato, tamaño, fecha de creación y ruta completa.
* **Rendimiento Optimizado:** Utiliza hilos de procesamiento (`threading`) para escanear carpetas pesadas en segundo plano sin congelar la interfaz de usuario, mostrando una barra de progreso en tiempo real.
* **Eliminación Segura:** Requiere selección manual y confirmación antes de enviar cualquier archivo a la papelera o eliminarlo permanentemente.
* **Sin Dependencias Externas:** Construido íntegramente con las librerías estándar de Python (`tkinter`, `os`, `hashlib`, etc.). No requiere instalaciones adicionales mediante `pip`.

## ⚙️ Instalación y Uso

Al estar basado en la librería estándar, puedes usarlo al instante en cualquier equipo con Python instalado.

1. Clona este repositorio en tu ordenador:
   ```bash
   git clone [https://github.com/TU_USUARIO/limpiador-duplicados.git](https://github.com/TU_USUARIO/limpiador-duplicados.git)

2. Navega al directorio del proyecto:
   ```bash
   cd limpiador-duplicados

3. Ejecuta la aplicación:
    ```bash
    python "Eliminar Duplicados V01 by JMCG.py"


## 👨‍💻 Autor

Jose Manuel Caamaño González | Arquitecto Técnico & BIM Manager.
Digital Product Lead | ConTech & Digital Twin SaaS | BIM, Energy Modeling & Sustainability | Data Analytics (SQL, Power BI)

Hecho con código y café desde A Coruña. ☕

Jose Manuel Caamaño González | [LinkedIn](https://www.linkedin.com/in/jmcaamanog/)

Acuérdate de cambiar `TU_USUARIO` en el bloque de instalación por el tuyo de GitHub. Pégalo en tu VS Code, haz el "Commit" y "Sync Changes" que te comenté antes, y lo tendrás brillando en la web en cuestión de segundos. ¡Dale caña!
