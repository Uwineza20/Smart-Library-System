# 📚 Smart Library System

A Python package that demonstrates advanced Python features including:

- Object-Oriented Programming (OOP)
- Magic Methods (Dunder Methods)
- Decorators
- Closures
- Iterable Containers
- Professional Package Structure

This system manages books without using an external database.

---

## 🚀 Features

### Book Class
- `__str__` → User-friendly display (`Title by Author`)
- `__len__` → Returns number of pages
- `__eq__` → Books are equal if title + author match

### Library Class
- Stores Book objects
- Iterable container (`for book in library`)
- Borrow and return books
- Role-based access control for adding books

### Decorators & Closures
- `track_access` → Logs timestamp, method name, arguments
- `permission_check(role)` → Restricts method access by role

---

## 📦 Project Structure
