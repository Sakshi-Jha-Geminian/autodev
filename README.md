# 🚀 Autodev — Smart CLI Dev Environment Manager

Autodev is an intelligent command-line tool that simplifies software installation and development environment setup using natural language commands.

Instead of remembering complex commands, just type what you want:

```bash
autodev "install git"
autodev "setup web dev"
autodev "install node" --preview
```

---

## ✨ Features

### 📦 1. Smart Package Installation

* Install packages using simple commands
* Automatically detects package manager (APT / DNF)
* Example:

  ```bash
  autodev "install git"
  ```

---

### 🔁 2. Multi-Level Fallback System

If installation fails:

* Tries package manager (apt/dnf)
* Falls back to:

  * Snap
  * Flatpak

---

### ⚡ 3. Custom Installers

Supports special installers for tools like:

* Git (custom logic)
* Extendable for more tools

---

### 🧠 4. Natural Language Parsing

No strict syntax required:

```bash
autodev "install node"
autodev "setup python dev"
```

---

### 🛠️ 5. Multi-Environment Setup

#### 🌐 Web Development

```bash
autodev "setup web dev"
```

Installs:

* git
* nodejs
* npm
* docker
* vscode (code)

---

#### 🐍 Python Development

```bash
autodev "setup python dev"
```

Installs:

* python3
* pip
* venv
* jupyter

---

#### ⚙️ DevOps Environment

```bash
autodev "setup devops"
```

Installs:

* git
* docker
* kubectl
* terraform

---

### 👁️ 6. Preview Mode (Safe Mode)

See what will happen without executing:

```bash
autodev "install node" --preview
```

---

### ↩️ 7. Undo Feature (🔥 Rare Feature)

Reverts last installation:

```bash
autodev "undo"
```

Tracks history using:

```
utils/history.log
```

---

### 💡 8. Smart Suggestions

After installing a tool, suggests related tools:

Example:

```bash
autodev "install node"
```

Output:

```
💡 You may also want:
→ npm
→ nvm
```

---

### 🔍 9. Project Detection (Basic)

Automatically detects project type and sets up environment.

---

### 🧾 10. Command History Tracking

Stores executed commands for:

* Undo
* Debugging
* Transparency

---

## 🏗️ Project Structure

```
autodev/
│
├── engine/
│   ├── main.py
│   ├── installers/
│   ├── suggestions.py
│   ├── full_setup.py
│   ├── undo.py
│   ├── explainer.py
│   └── ...
│
├── utils/
│   └── history.log
│
├── install.sh
└── README.md
```

---

## ⚙️ Installation

```bash
git clone https://github.com/Sakshi-Jha-Geminian/autodev.git
cd autodev
chmod +x install.sh
./install.sh
```

---

## 🚀 Usage

### Install a package

```bash
autodev "install git"
```

### Setup environments

```bash
autodev "setup web dev"
autodev "setup python dev"
autodev "setup devops"
```

### Preview commands

```bash
autodev "install docker" --preview
```

### Undo last action

```bash
autodev "undo"
```

---

## 🧠 How It Works

1. Parses natural language input
2. Detects intent (install / setup / undo)
3. Detects system package manager
4. Executes installation
5. Falls back if needed
6. Logs command history
7. Suggests related tools

---

## ⚠️ Limitations

* Some tools (like `nvm`) require shell reload:

  ```bash
  source ~/.bashrc
  ```
* Not all packages are available via apt/snap/flatpak
* Project detection is basic (can be improved)

---

## 🔮 Future Improvements

* Config file (~/.autodevrc)
* Better project detection
* AI-based recommendations
* Cross-platform support (Windows/Mac)
* Plugin system for custom installers

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repo
2. Create a branch
3. Submit a PR

---

## 👩‍💻 Author

**Sakshi Jha**

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub!

