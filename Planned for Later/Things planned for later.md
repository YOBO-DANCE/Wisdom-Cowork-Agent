
### 1. Cut Completely

* **QLoRA / Unsloth Fine-Tuning (`Qwen3.5-2B` / `9B`):** Training datasets, Kaggle/Colab GPU setups, GGUF exports, and tool-call tuning eat weeks without adding basic functionality.
* **Custom & Swappable Personalities (`personalities.json`):** Writing system prompts, tone templates, and voice-switching commands is pure polish—not core automation.
* **Jarvis Habit Memory (`"The usual, sir?"`):** Time-window grouping (`datetime`), frequency counters (`collections`), and routine confirmation loops add extra state bugs before single commands even work reliably.
* **Two-Model Escalation Architecture:** Running a small router *plus* a second fine-tuned agent model doubles your prompt logic and VRAM risk.
* **Experimental Quantization Kernels (Samsung `LittleBit-2` / `BitNet` / `llama-cpp-python`):** Custom C++/CUDA compilation and sub-1-bit workarounds burn days on environment errors.

---

### 2. Cut From My Module Learning List

* **`collections` (`Counter`, `defaultdict`):** Only needed for habit frequency tracking.
* **`datetime`:** Only needed for time-based routine detection.
* **`sqlite3`:** Unnecessary overhead—plain text or simple JSON is plenty if needed later.
* **`re` (Regex):** Skip complex pattern matching; let `Qwen3.5-0.8B` + `pydantic` return clean target strings directly.
* **`httpx` / `requests` / Web Search APIs (Tavily, DuckDuckGo):** Cut live web-search escalation for now; stick to local desktop control + simple browser URL opening.