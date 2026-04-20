# PySide6 GUI Example

This is a simple example of how to create a GUI application using PySide6.

## Example Code

```python
import sys
from PySide6.QtWidgets import QApplication, QLabel, QMainWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('PySide6 Example')
        self.setGeometry(100, 100, 300, 200)

        label = QLabel('Hello, PySide6!', self)
        label.setGeometry(50, 50, 200, 50)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
```

## Converting from PyQt to PySide6

When converting from PyQt to PySide6, consider the following differences:
1. **Import Statements**: Change import statements from `PyQt5` to `PySide6`. For example:
   - Replace `from PyQt5.QtWidgets import ...` with `from PySide6.QtWidgets import ...`

2. **Functionality**: Some functions may have slightly different signatures or behavior. Always refer to the official documentation of PySide6 for any discrepancies.

3. **Licensing**: PySide6 is officially supported by the Qt Company and is available under the LGPL. Ensure compliance with its licensing when using it in commercial applications.

4. **Tools**: If you are using the `pyuic5` tool to convert `.ui` files to Python code, switch to `pyside6-uic` accordingly.

### Example Conversion
In PyQt:
```python
from PyQt5.QtWidgets import ...
```
In PySide6:
```python
from PySide6.QtWidgets import ...
```

For more information about PySide6, consult the [official documentation](https://doc.qt.io/qtforpython/).