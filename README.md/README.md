# Python Network Scanner 🔍

Herramienta de escaneo de puertos TCP desarrollada en Python para prácticas de ciberseguridad ofensiva (Red Team / Pentesting).

---

## 🚀 Features
- TCP Port Scanning
- Multithreading (escaneo rápido)
- Detección de puertos abiertos
- Generación automática de reportes
- Estructura profesional de proyecto
- CLI arguments (start port, end port, threads)

---

## 📦 Instalación

Clonar repositorio:

git clone <TU-REPO-URL>

Entrar a la carpeta:

cd python-network-scanner

---

## ▶️ Uso

Escaneo básico:

python src/scanner.py 192.168.1.1

Escaneo avanzado:

python src/scanner.py 192.168.1.1 -s 20 -e 1000 -t 200

---

## 📁 Estructura del proyecto

src/ → código fuente  
docs/ → documentación técnica  
reports/ → reportes automáticos  
screenshots/ → evidencias  
README.md → documentación principal  

---

## 📊 Ejemplo de salida

[OPEN] Port 80  
[OPEN] Port 443  

Reporte generado automáticamente en:

reports/scan_192.168.1.1_20260219_153000.txt

---

## 🧠 Tecnologías usadas
- Python
- socket
- threading
- argparse
- Git & GitHub

---

## 🎯 Objetivo del proyecto
Practicar habilidades de:
- Networking
- Pentesting básico
- Automatización
- Desarrollo de herramientas ofensivas

---

## 👨‍💻 Autor
Juan Garzon  
Cybersecurity Student | Red Team Learner



