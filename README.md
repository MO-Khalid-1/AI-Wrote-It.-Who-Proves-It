<div align="center">

<img src="src/banner.svg" width="100%" alt="AI Wrote It. Who Proves It? by Mohamed Khalid, ITI AI Track">

### [▶ Try the live demo]([STREAMLIT_LINK](https://ai-wrote-it-who-proves-it.streamlit.app/)) &nbsp;|&nbsp; [📊 Get the slides](https://drive.google.com/file/d/1GpipLTMMbbzERdH8MYy9Hlx84C_CZGuX/view?usp=sharing)

</div>

---

## 🚗 Chapter 1: Python drives, but who’s the engine?

<img src="src/car.svg" width="100%" alt="A car: Python steers, C++ and CUDA are the engine, GPUs do the work">

## 🌉 Chapter 2: 3,000 lines of AI code

<img src="src/bridge.svg" width="100%" alt="Cars crossing a bridge: tests versus proofs">

## 💡 Chapter 3: Who catches what?

AI can write code faster than we can read it. So how do we know it’s right?

| | What it helps with | What it can’t do |
|---|---|---|
| 🧪 **Tests** | Try chosen examples quickly | Cover every possible input |
| 🦀 **Rust** | Memory safety in safe code | Tell that `+` should be `−` |
| ✅ **Rattle** | Prove code against a contract | Fix a wrong contract |

## 🎮 Now break it yourself

![Demo preview](src/preview.png)

| Try this | What you see | How real it is |
|---|---|---|
| 🎤 **Take turns / All together** | Four jobs racing | JavaScript illustration of the GIL idea, not Python |
| 🧠 **Run C++ / Compile Rust** | A use-after-free bug | Messages are simulated |
| 💸 **Weak test / Check contract** | A money transfer bug | Checks many inputs, not a formal proof |

## 🖼️ The slides

![Slide previews](src/slides.png)

> Download the file and open it in **PowerPoint** to see the animations.

## 🚀 Run it on your computer

1. Download this repository (**Code → Download ZIP**) and unzip it.
2. Open `demo.html` in your browser.
3. Open `Rust_Rattle_AI.ppsx` for the slideshow.

## 📁 Files

| File | Purpose |
|---|---|
| `Rust_Rattle_AI.ppsx` / `.pptx` | Slideshow / editable slides |
| `demo.html` | Interactive demo |
| `streamlit_app.py`, `requirements.txt` | Streamlit hosting |

## 🎯 Three takeaways

1. **Rust protects memory, not your math.**
2. **Tests check samples.**
3. **Proofs check code against your spec.**

<details>
<summary><b>📚 References</b></summary>

- [Microsoft MSRC: a safer systems language](https://www.microsoft.com/en-us/msrc/blog/2019/07/we-need-a-safer-systems-programming-language)
- [Python free-threading](https://docs.python.org/3/howto/free-threading-python.html) and [PEP 779](https://peps.python.org/pep-0779/)
- [Rust Book: memory leaks](https://rust-lang.github.io/book/ch15-06-reference-cycles.html)
- [PyO3 free-threading](https://docs.rs/crate/pyo3/latest/source/guide/src/free-threading.md)
- [Anthropic Rattle](https://github.com/anthropics/rattle)

</details>

## 🙏 Thanks

Thank you to **Eng. Noha Shehab** and **ITI** for the support and the opportunity.

---
