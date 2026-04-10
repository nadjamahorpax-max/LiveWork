import sys, os, datetime

class LifeWorkOS:
    def __init__(self):
        self.memori = {}

    def eksekusi(self, baris):
        # 1. TAMPILAN
        if baris.startswith("cetak("):
            print(f" >> {baris.split('\"')[1]}")
        
        # 2. INPUT USER
        elif baris.startswith("tanya("):
            bg = baris.replace("tanya(", "").replace(")", "").split(",")
            var = bg[0].strip()
            label = bg[1].strip().replace('"', '')
            isi = input(f" [?] {label}: ")
            try: self.memori[var] = int(isi)
            except: self.memori[var] = isi

        # 3. MANAJEMEN FILE & FOLDER
        elif baris.startswith("gawe_folder("):
            folder = baris.split('\"')[1]
            os.makedirs(folder, exist_ok=True)
            print(f" [+] Folder '{folder}' dadi!")
        
        elif baris.startswith("gawe_file("):
            file = baris.split('\"')[1]
            with open(file, 'w') as f: f.write("// File LifeWork")
            print(f" [!] File '{file}' dadi!")

        elif baris.startswith("busak("):
            target = baris.split('\"')[1]
            if os.path.exists(target):
                if os.path.isdir(target): os.rmdir(target)
                else: os.remove(target)
                print(f" [-] '{target}' wis dibusak!")

        # 4. SISTEM & HARDWARE
        elif baris == "cek_baterai()":
            os.system("termux-battery-status")
        elif baris == "cek_jam()":
            print(f" [🕒] Jam saiki: {datetime.datetime.now()}")

        # 5. LOGIKA & HASIL
        elif baris.startswith("hasil("):
            v = baris.replace("hasil(", "").replace(")", "").strip()
            print(f" [=] DATA {v}: {self.memori.get(v, 'Ora ono')}")
        
        elif "=" in baris:
            n, i = baris.split("=")
            try: self.memori[n.strip()] = eval(i.strip(), {}, self.memori)
            except: self.memori[n.strip()] = i.strip().replace('"', '')

    def run(self, file):
        if not os.path.exists(file): return
        with open(file, 'r') as f:
            for b in f:
                b = b.strip()
                if b and not b.startswith("//"): self.eksekusi(b)

if __name__ == "__main__":
    if len(sys.argv) > 1: LifeWorkOS().run(sys.argv[1])
