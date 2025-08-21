# Quadratic Equation Solver

This Python script solves **quadratic equations** of the form *ax² + bx + c = 0* and returns the roots (real or complex).

---

## Formula Used

The script uses the quadratic formula:

x = (-b ± √(b² - 4ac)) / (2a)

Where:  
- *a* → coefficient of x²  
- *b* → coefficient of x  
- *c* → constant term  

Depending on the discriminant (*D = b² - 4ac*):  
- **D > 0** → Two real roots  
- **D = 0** → One real root  
- **D < 0** → Two complex roots  

---

## How to Run

Save the file as `quadratic_solver.py` and run it:

```bash
python quadratic_solver.py
