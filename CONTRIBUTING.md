# Contributing to YoloPoth26

Thanks for your interest in contributing! Here's how to get started.

---

## Getting Started

1. **Fork** the repository
2. **Clone** your fork:
   ```bash
   git clone https://github.com/yourusername/YoloPoth26.git
   cd YoloPoth26
   ```
3. **Create a branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```
4. **Set up** the development environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # Windows
   pip install -r requirements.txt
   ```

---

## Development Guidelines

### Code Style

- Use **Python 3.10+** features
- Follow **PEP 8** conventions
- Add **docstrings** to all functions and classes
- Use **type hints** where possible

### Project Structure

- `app.py` — Home page only
- `pages/` — One file per detection mode
- `utils/model_utils.py` — All inference logic
- `utils/ui_components.py` — All CSS and UI components
- `config/config.yaml` — All configurable values

### UI Changes

- All CSS goes in `utils/ui_components.py` → `apply_custom_css()`
- Use CSS variables defined in `:root` for colors and spacing
- Maintain the dark theme aesthetic
- Test on Chrome, Firefox, and Edge

### Model Changes

- Keep the `YOLODetector` class interface stable
- Test with both CPU and GPU
- Ensure backward compatibility with existing config.yaml

---

## Pull Request Process

1. **Update documentation** if your change affects usage
2. **Test** your changes locally with `streamlit run app.py`
3. **Commit** with clear, descriptive messages:
   ```
   feat: add severity scoring to detection stats
   fix: resolve webcam crash on camera index > 0
   docs: update README with new training instructions
   ```
4. **Push** to your fork and open a PR
5. **Describe** your changes in the PR description

---

## Reporting Issues

When opening an issue, include:

- **OS and Python version**
- **Steps to reproduce**
- **Expected vs actual behavior**
- **Screenshots** if UI-related
- **Error logs** if applicable

---

## Areas for Contribution

| Area | Examples |
|------|---------|
| 🎨 UI/UX | New themes, animations, responsive improvements |
| 🤖 Model | Training improvements, new architectures, data augmentation |
| 📊 Features | PDF reports, GPS mapping, severity scoring |
| 🧪 Testing | Unit tests, integration tests, CI/CD |
| 📝 Docs | Tutorials, examples, translations |
| 🐛 Bugs | Bug fixes, edge cases, error handling |

---

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
