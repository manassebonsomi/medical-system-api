# 🏥 Medical System API – Healthcare Backend REST API

## 📌 Description
Le **Medical System API** est une API backend REST développée pour gérer les données d’un système médical digitalisé.

Elle fournit une architecture centralisée permettant la gestion des patients, médecins, consultations et autres données médicales, avec une structure prête pour l’intégration avec des applications web ou mobiles.

---

## 🎯 Objectifs du projet

- Créer une API backend pour un système médical complet
- Centraliser et structurer les données de santé
- Fournir une base solide pour des applications frontend/mobile
- Faciliter la communication entre services (web, mobile, admin)
- Appliquer une architecture REST scalable et maintenable

---

## ⚙️ Fonctionnalités

- 👤 Gestion des patients (CRUD)
- 👨‍⚕️ Gestion des médecins et personnel médical
- 📋 Gestion des consultations médicales
- 🏥 Organisation des dossiers médicaux
- 🔐 Authentification et sécurisation des accès (si implémentée)
- 📡 API REST structurée pour intégration externe
- 🔄 Communication entre modules du système

---

## 🧠 Technologies utilisées

- Node.js / PHP (selon implémentation du projet)
- Express.js (si Node.js)
- MySQL / PostgreSQL
- REST API architecture
- JSON data format
- Git & GitHub

---

## 🏗️ Architecture

Le projet suit une architecture backend classique :

- Controllers → logique métier
- Models → gestion des données
- Routes → endpoints API
- Database → stockage des données médicales
- Middleware → sécurité / validation (si présent)

---

## 🚀 Installation

```bash
# Cloner le projet
git clone https://github.com/manassebonsomi/medical-system-api

# Entrer dans le dossier
cd medical-system-api

# Installer les dépendances (si Node.js)
npm install

# Configurer les variables d'environnement
cp .env.example .env

# Lancer le serveur
npm run dev
