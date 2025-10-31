import tkinter as tk
from tkinter import ttk, messagebox

# ====== 計算ロジック部分 ======

def get_eyebolt(diameter):
    """金型外径から使用可能なアイボルトサイズを決定"""
    if diameter <= 100:
        return ["M8"]
    elif diameter <= 150:
        return ["M8", "M10"]
    elif diameter <= 300:
        return ["M10", "M12"]
    elif diameter < 501:
        return ["M12", "M16"]
    else:
        return ["M16", "M20"]

def calc_pcd(outer_diameter, eyebolt_allowance=32.6, cut_value=20):
    """P.C.D = 外径 - 20 - アイボルト寸法補正値（小数点2.5mm単位で切り捨て）"""
    pcd = outer_diameter - cut_value - eyebolt_allowance
    pcd = int(pcd // 2.5 * 2.5)
    return pcd

def get_depth_and_chamfer(eyebolt):
    """表2に基づくタップ深さ（ℓ）と面取り（C）"""
    table = {
        "M6":  {"depth": 12, "chamfer": "C1"},
        "M8":  {"depth": 16, "chamfer": "C1"},
        "M10": {"depth": 20, "chamfer": "C2"},
        "M12": {"depth": 24, "chamfer": "C2"},
        "M16": {"depth": 30, "chamfer": "C2"},
        "M20": {"depth": 34, "chamfer": "C3"},
    }
    return table.get(eyebolt, {"depth": None, "chamfer": None})


# ====== GUI部分 ======

class TappingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("吊りタップ計算アプリ")
        self.root.geometry("420x360")
        self.root.resizable(False, False)
        
        # タイトル
        tk.Label(root, text="吊りタップ 標準設定計算", font=("Meiryo", 16, "bold")).pack(pady=10)
        
        # 金型外径入力
        frame1 = tk.Frame(root)
        frame1.pack(pady=5)
        tk.Label(frame1, text="金型外径 (mm):", font=("Meiryo", 12)).grid(row=0, column=0, padx=5)
        self.entry_dia = tk.Entry(frame1, width=10, font=("Meiryo", 12))
        self.entry_dia.grid(row=0, column=1)
        tk.Button(frame1, text="決定", command=self.show_eyebolts).grid(row=0, column=2, padx=10)
        
        # アイボルト選択
        self.eyebolt_var = tk.StringVar()
        tk.Label(root, text="使用するアイボルトを選択:", font=("Meiryo", 12)).pack(pady=5)
        self.combo = ttk.Combobox(root, textvariable=self.eyebolt_var, state="readonly", width=10, font=("Meiryo", 12))
        self.combo.pack()
        
        # 計算ボタン
        tk.Button(root, text="計算", command=self.calculate, bg="#4CAF50", fg="white",
                  font=("Meiryo", 12, "bold"), width=15).pack(pady=15)
        
        # 結果表示
        self.result_label = tk.Label(root, text="", justify="left", font=("Consolas", 12))
        self.result_label.pack(pady=10)
        
    def show_eyebolts(self):
        try:
            dia = float(self.entry_dia.get())
        except ValueError:
            messagebox.showerror("エラー", "数値を入力してください。")
            return
        possible = get_eyebolt(dia)
        self.combo["values"] = possible
        self.combo.current(0)
        messagebox.showinfo("選択可能なアイボルト", f"使用可能サイズ: {', '.join(possible)}")
    
    def calculate(self):
        try:
            dia = float(self.entry_dia.get())
            eyebolt = self.eyebolt_var.get()
            if not eyebolt:
                messagebox.showerror("エラー", "アイボルトを選択してください。")
                return
        except ValueError:
            messagebox.showerror("エラー", "金型外径を正しく入力してください。")
            return
        
        pcd = calc_pcd(dia)
        spec = get_depth_and_chamfer(eyebolt)
        
        result_text = (
            f"--- 計算結果 ---\n"
            f"アイボルト: {eyebolt}\n"
            f"P.C.D: {pcd} mm\n"
            f"タップ深さ (ℓ): {spec['depth']} mm\n"
            f"面取り (C): {spec['chamfer']}"
        )
        self.result_label.config(text=result_text)


# ====== アプリ起動 ======
if __name__ == "__main__":
    root = tk.Tk()
    app = TappingApp(root)
    root.mainloop()
