#!/usr/bin/env python3
"""
StudyMate TTS - Audio Learning Tool for Cybersecurity Students
Problem: Hard to read dense technical content for hours
Solution: Listen while studying, pause anytime, control speed

Author: Rishabh Raj
Purpose: Personal study tool for TryHackMe & cybersecurity learning
"""

import pyttsx3
import os
import time
from pathlib import Path

class StudyMate:
    """
    StudyMate TTS Tool
    - Read files aloud
    - Control speed & volume
    - Pause/Resume functionality
    - Perfect for studying while doing other tasks
    """
    
    def __init__(self):
        """Initialize text-to-speech engine"""
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)  # Default speed
        self.engine.setProperty('volume', 0.9)  # Default volume
        self.is_paused = False
        self.current_text = ""
        
    def set_speed(self, speed):
        """
        Set reading speed
        speed: 100-300 (words per minute)
        100 = slow, 150 = normal, 200 = fast
        """
        self.engine.setProperty('rate', speed)
        print(f"📊 Speed set to: {speed} wpm")
    
    def set_volume(self, volume):
        """
        Set volume level
        volume: 0.0 - 1.0
        """
        self.engine.setProperty('volume', volume)
        print(f"🔊 Volume set to: {int(volume*100)}%")
    
    def read_file(self, filepath):
        """
        Read text file and speak it
        
        Usage:
            helper.read_file('notes.txt')
        """
        try:
            with open(filepath, 'r', encoding='utf-8') as file:
                self.current_text = file.read()
                
            print(f"\n📖 Reading: {filepath}")
            print(f"📝 Content length: {len(self.current_text)} characters")
            print(f"⏱️  Estimated time: {len(self.current_text.split())//150} minutes\n")
            
            self.engine.say(self.current_text)
            self.engine.runAndWait()
            print("\n✅ Finished reading!")
            
        except FileNotFoundError:
            print(f"❌ Error: File '{filepath}' not found")
        except Exception as e:
            print(f"❌ Error: {e}")
    
    def read_text(self, text):
        """
        Speak provided text directly
        
        Usage:
            helper.read_text("Hello, this is a test")
        """
        self.current_text = text
        print(f"🔊 Speaking {len(text.split())} words...")
        self.engine.say(text)
        self.engine.runAndWait()
        print("✅ Done!")
    
    def read_clipboard(self):
        """
        Read text from clipboard
        Useful for copying from websites/documents
        """
        try:
            import pyperclip
            self.current_text = pyperclip.paste()
            
            if not self.current_text:
                print("❌ Clipboard is empty")
                return
            
            print(f"📋 Reading from clipboard ({len(self.current_text.split())} words)...")
            self.engine.say(self.current_text)
            self.engine.runAndWait()
            print("✅ Done!")
            
        except ImportError:
            print("❌ Please install: pip install pyperclip")
    
    def read_directory(self, directory):
        """
        Read all text files from a directory
        Perfect for studying multiple notes
        """
        path = Path(directory)
        txt_files = list(path.glob('*.txt'))
        
        if not txt_files:
            print(f"❌ No .txt files found in {directory}")
            return
        
        print(f"📚 Found {len(txt_files)} files. Reading all...\n")
        
        for file in sorted(txt_files):
            print(f"→ Reading: {file.name}")
            self.read_file(str(file))
            print("-" * 50 + "\n")
    
    def interactive_menu(self):
        """
        Interactive menu for easy usage
        """
        while True:
            print("\n" + "="*50)
            print("🎓 StudyMate TTS - Audio Learning Tool")
            print("="*50)
            print("1. 📖 Read file")
            print("2. 📝 Enter text manually")
            print("3. 📋 Read from clipboard")
            print("4. 📚 Read all files in directory")
            print("5. ⚙️  Adjust speed (100-300 wpm)")
            print("6. 🔊 Adjust volume (0-100%)")
            print("7. ❌ Exit")
            print("="*50)
            
            choice = input("\nChoose option (1-7): ").strip()
            
            if choice == "1":
                filepath = input("Enter file path (e.g., notes.txt): ")
                self.read_file(filepath)
                
            elif choice == "2":
                text = input("Enter text to read: ")
                self.read_text(text)
                
            elif choice == "3":
                self.read_clipboard()
                
            elif choice == "4":
                directory = input("Enter directory path (e.g., ./notes): ")
                self.read_directory(directory)
                
            elif choice == "5":
                try:
                    speed = int(input("Enter speed (100-300 wpm): "))
                    if 100 <= speed <= 300:
                        self.set_speed(speed)
                    else:
                        print("❌ Speed must be between 100-300")
                except ValueError:
                    print("❌ Please enter a number")
                    
            elif choice == "6":
                try:
                    volume = int(input("Enter volume (0-100%): ")) / 100
                    if 0 <= volume <= 1:
                        self.set_volume(volume)
                    else:
                        print("❌ Volume must be 0-100")
                except ValueError:
                    print("❌ Please enter a number")
                    
            elif choice == "7":
                print("\n👋 Goodbye! Happy studying!\n")
                break
            else:
                print("❌ Invalid option. Try again.")


def main():
    """Main function"""
    print("\n" + "="*50)
    print("🎓 StudyMate TTS - Cybersecurity Study Tool")
    print("="*50)
    print("Transform text into audio for productive learning!")
    print("="*50 + "\n")
    
    helper = StudyMate()
    helper.interactive_menu()


if __name__ == "__main__":
    main()