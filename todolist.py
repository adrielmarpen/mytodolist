#!/usr/bin/env python3
"""Aplikasi To-Do List Sederhana"""

import json
import os

class TodoList:
    def __init__(self, filename="todos.json"):
        self.filename = filename
        self.todos = []
        self.load()
    
    def load(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r', encoding='utf-8') as f:
                self.todos = json.load(f)
    
    def save(self):
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(self.todos, f, indent=2, ensure_ascii=False)
    
    def add(self, task):
        self.todos.append({"task": task, "done": False})
        self.save()
        print(f"✅ Tugas ditambahkan: {task}")
    
    def show(self):
        if not self.todos:
            print("📭 Tidak ada tugas")
            return
        print("\n📋 DAFTAR TUGAS:")
        for i, item in enumerate(self.todos, 1):
            status = "✅" if item["done"] else "⭕"
            print(f"{i}. [{status}] {item['task']}")
        print()
    
    def done(self, idx):
        if 0 < idx <= len(self.todos):
            self.todos[idx-1]["done"] = True
            self.save()
            print(f"✅ Tugas selesai: {self.todos[idx-1]['task']}")
        else:
            print("❌ Nomor tidak valid")
    
    def delete(self, idx):
        if 0 < idx <= len(self.todos):
            task = self.todos.pop(idx-1)
            self.save()
            print(f"🗑️  Tugas dihapus: {task['task']}")
        else:
            print("❌ Nomor tidak valid")

def main():
    todo = TodoList()
    
    print("\n📝 APLIKASI TO-DO LIST")
    print("=" * 40)
    
    while True:
        print("\n1. Tambah tugas")
        print("2. Lihat tugas")
        print("3. Tandai selesai")
        print("4. Hapus tugas")
        print("5. Keluar")
        
        choice = input("\nPilih (1-5): ").strip()
        
        if choice == '1':
            task = input("Tugas baru: ").strip()
            if task:
                todo.add(task)
        elif choice == '2':
            todo.show()
        elif choice == '3':
            todo.show()
            try:
                idx = int(input("Nomor tugas: "))
                todo.done(idx)
            except ValueError:
                print("❌ Masukkan angka!")
        elif choice == '4':
            todo.show()
            try:
                idx = int(input("Nomor tugas: "))
                todo.delete(idx)
            except ValueError:
                print("❌ Masukkan angka!")
        elif choice == '5':
            print("\n👋 Sampai jumpa!")
            break
        else:
            print("❌ Pilihan tidak valid")

if __name__ == "__main__":
    main()
