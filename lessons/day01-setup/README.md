# Day 1 — Setup aur First Program

Aaj hum do cheezein karenge:
1. Python install karna (sirf ek baar)
2. Pehla program likhna — "Hello, World!"

---

## Step 1: Python install karo

### Agar Windows ho:

1. [python.org/downloads](https://www.python.org/downloads/) pe jao
2. Bada yellow button "Download Python 3.x.x" click karo
3. Installer chalao — **bohot zaroori:** neeche wale checkbox **"Add Python to PATH"** pe tick lagao
4. "Install Now" dabao, ho jayega

### Agar Mac ho:

Terminal kholo aur ye type karo:
```bash
brew install python3
```
(Agar `brew` nahi hai, to [brew.sh](https://brew.sh) se install kar lo pehle.)

### Agar Linux ho:

Zyadatar me already hota hai. Check karo:
```bash
python3 --version
```

## Step 2: Check karo install hua ya nahi

Terminal / Command Prompt kholo aur type karo:

```bash
python --version
```

Agar `Python 3.11.x` ya koi 3.x number dikhe — **ho gaya!** 🎉

Agar `python` kaam nahi kare, to `python3 --version` try karo.

---

## Step 3: Code editor install karo

Sabse best free editor: **VS Code**

1. [code.visualstudio.com](https://code.visualstudio.com/) pe jao
2. Download karo, install karo
3. VS Code kholo → left side "Extensions" icon → "Python" search karo → Microsoft wali install karo

---

## Step 4: Pehla Program likho

Is folder me ek file hai: `hello.py`. Usko kholo aur dekho.

Code ye hai:

```python
print("Hello, World!")
print("Mera naam ___ hai")
print("Main coding seekh raha hoon")
```

**Ab khud likho:**

1. VS Code me ek naya folder banao — `my-practice` naam se
2. Uske andar `hello.py` file banao
3. Upar wala code **haath se type karo** (copy mat karo)
4. `___` ki jagah apna naam daalo
5. Save karo (`Ctrl+S` ya `Cmd+S`)

## Step 5: Code run karo

VS Code me terminal kholo (menu: `Terminal → New Terminal`), phir type karo:

```bash
python hello.py
```

(Ya `python3 hello.py` agar upar wala na chale.)

Output aayega:
```
Hello, World!
Mera naam Aneee hai
Main coding seekh raha hoon
```

**Mubarak ho!** 🎉 Aapne pehla Python program likh liya.

---

## Samajh lo kya hua

- `print(...)` — ek **function** hai jo screen pe kuch likh deta hai
- `"Hello, World!"` — ek **string** hai (text), double quotes me likhte hain
- Har line ek alag command hai, upar se neeche execute hoti hai

---

## Practice (5 minute)

`practice.md` kholo aur sawaal solve karo.

---

Done? Chalo Day 2 pe! → [day02-variables](../day02-variables/)
