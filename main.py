import os
import tkinter as tk
from tkinter import messagebox, StringVar, Radiobutton
import matplotlib.pyplot as plt
import datamanager as dm
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class App:

    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Expense Manager")
        self.window.state("zoomed")
        self.showloginscreen()
        self.window.mainloop()

    def clearscreen(self):
        for widget in self.window.winfo_children():
            widget.destroy()

    def showloginscreen(self):

        self.add_label = tk.Label(self.window, text="Yeni Harcama Listesi İsmi")
        self.add_label.pack(pady=5)

        self.add_entry = tk.Entry(self.window, width=30)
        self.add_entry.pack(pady=5)

        self.add_button = tk.Button(self.window,text="Yeni Harcama Listesi Oluşturma",command=self.createlist)
        self.add_button.pack(pady=5)

        self.exist_label = tk.Label(self.window, text="Mevcut Harcama Listeleri")
        self.exist_label.pack(pady=5)

        self.exist_listbox = tk.Listbox(self.window)
        self.exist_listbox.pack(pady=5)

        files = dm.get_csv_files()
        for file in files:
            self.exist_listbox.insert(tk.END, file.replace(".csv", ""))

        self.exist_button = tk.Button(self.window,text="Seçili Listeyi Açın",command=self.openlist)
        self.exist_button.pack(pady=5)

        self.delete_button=tk.Button(self.window,text="Seçili Listeyi Silin",command=self.deletelist)
        self.delete_button.pack(pady=5)

    def openlist(self):

        try:
            self.index = self.exist_listbox.curselection()
            self.selected_list = self.exist_listbox.get(self.index)
            self.data=dm.DataManager(self.selected_list)
            self.clearscreen()
            self.showmainscreen()
        except FileNotFoundError:
            tk.messagebox.showinfo("Hata", "Dosya bulunamadı veya bozulmuş.")
        except:
            tk.messagebox.showerror("Hata", "Lütfen bir liste seçin.")

    def deletelist(self):

        try:
            self.index = self.exist_listbox.curselection()
            self.selected_list = self.exist_listbox.get(self.index)
            confirm=tk.messagebox.askyesno("Onay","Seçili listeyi silmek istediğinize emin misiniz?")
            if confirm:
                os.remove(f"{self.selected_list}.csv")
                self.exist_listbox.delete(0, tk.END)
                dm.get_csv_files()
                for files in dm.get_csv_files():
                    self.exist_listbox.insert(tk.END, files.replace(".csv", ""))
        except FileNotFoundError:
            tk.messagebox.showinfo("Hata", "Dosya bulunamadı veya bozulmuş.")
        except:
            tk.messagebox.showerror("Hata", "Lütfen bir liste seçin.")

    def createlist(self):

        self.filename=self.add_entry.get()

        if self.filename.strip()=="":
            tk.messagebox.showerror("Hata","Lütfen liste ismini girin.")
        else:
            self.data=dm.DataManager(self.filename)
            self.clearscreen()
            self.showmainscreen()

    def showmainscreen(self):

        self.left_panel=tk.Frame(self.window)
        self.left_panel.pack(side="left",fill="both",expand=True)

        self.left_title = tk.Label(self.left_panel, text="Harcama Yönetimi", font=("Arial", 14, "bold"))
        self.left_title.pack(pady=10)

        self.expense_label=tk.Label(self.left_panel,text="Harcama İsmini Girin")
        self.expense_label.pack(pady=5)

        self.name_entry = tk.Entry(self.left_panel,width=30)
        self.name_entry.pack(pady=5)

        self.expense_date=tk.Label(self.left_panel,text="Harcama Tarihini Girin")
        self.expense_date.pack(pady=5)

        self.date_entry=tk.Entry(self.left_panel,width=30)
        self.date_entry.pack(pady=5)

        self.category_radio=tk.StringVar(value="Gıda")
        self.radio_button=tk.Radiobutton(self.left_panel, variable=self.category_radio, text="Gıda", value="Gıda")
        self.radio_button.pack(pady=2)
        self.radio_button1=tk.Radiobutton(self.left_panel, variable=self.category_radio, text="Ulaşım", value="Ulaşım")
        self.radio_button1.pack(pady=2)
        self.radio_button2=tk.Radiobutton(self.left_panel, variable=self.category_radio, text="Eğlence", value="Eğlence")
        self.radio_button2.pack(pady=2)
        self.radio_button3=tk.Radiobutton(self.left_panel, variable=self.category_radio, text="Fatura", value="Fatura")
        self.radio_button3.pack(pady=2)
        self.radio_button4=tk.Radiobutton(self.left_panel, variable=self.category_radio, text="Eğitim", value="Eğitim")
        self.radio_button4.pack(pady=2)
        self.radio_button5=tk.Radiobutton(self.left_panel, variable=self.category_radio, text="Diğer", value="Diğer")
        self.radio_button5.pack(pady=2)

        self.expense_amount=tk.Label(self.left_panel,text="Harcama Miktarını Tl Cinsinden Girin")
        self.expense_amount.pack(pady=5)

        self.amount_entry=tk.Entry(self.left_panel,width=30)
        self.amount_entry.pack(pady=5)

        self.add_button=tk.Button(self.left_panel,text="Ekle",command=self.expenseaddition)
        self.add_button.pack(pady=5)

        self.list_label=tk.Label(self.left_panel,text="Mevcut Harcamalar")
        self.list_label.pack(pady=5)

        self.current_listbox=tk.Listbox(self.left_panel,width=35 ,height=15)
        self.current_listbox.pack(pady=5)
        self.updateexpenselist()

        self.del_button=tk.Button(self.left_panel,text="Harcamayı sil",command=self.delexpense)
        self.del_button.pack(pady=5)

        self.right_panel = tk.Frame(self.window)
        self.right_panel.pack(side="right", fill="both", expand=True)

        self.right_title = tk.Label(self.right_panel, text="Bütçe Özet ve İstatistikler", font=("Arial", 14, "bold"))
        self.right_title.pack(pady=10)

        self.total_label = tk.Label(self.right_panel, text="Toplam Harcama: 0 TL", font=("Arial", 11))
        self.total_label.pack(pady=10)

        self.min_max_label = tk.Label(self.right_panel, text="En Yüksek / En Düşük: -", font=("Arial", 11))
        self.min_max_label.pack(pady=10)

        self.category_stats_label = tk.Label(self.right_panel, text="Kategori Dağılımı: -", font=("Arial", 11))
        self.category_stats_label.pack(pady=10)

        self.updatestats()

    def expenseaddition(self):

        self.expense_name=self.name_entry.get()
        self.expense_date=self.date_entry.get()
        self.expense_amount=self.amount_entry.get()
        self.expense_type=self.category_radio.get()

        if self.expense_amount.strip()=="" or self.expense_date.strip()=="" or self.expense_name.strip()=="" or self.expense_type.strip()=="":
            tk.messagebox.showerror("Hata","Lütfen tüm bilgileri girin.")
            return

        try:

            self.data.addexpense(self.expense_date,self.expense_type,self.expense_amount,self.expense_name)
            tk.messagebox.showinfo("Başarılı","Harcama başarıyla eklendi.")

            self.name_entry.delete(0,tk.END)
            self.amount_entry.delete(0,tk.END)
            self.date_entry.delete(0,tk.END)
            self.updateexpenselist()
            self.updatestats()

        except ValueError:
            tk.messagebox.showerror("Lütfen bilgileri doğru bir şekilde giriniz.")

    def updateexpenselist(self):

        self.current_listbox.delete(0,tk.END)
        df = self.data.getexpense()
        for index, row in df.iterrows():
            text = (f"{row['Date']} | {row['Category']} | {row['Price']} TL | {row['ExpenseName']}")
            self.current_listbox.insert(tk.END,text)

    def delexpense(self):

        self.del_index = self.current_listbox.curselection()
        if not self.del_index:
            tk.messagebox.showerror("Hata","Lütfen bir harcama seçin.")
            return
        confirm=tk.messagebox.askyesno("Onay","Seçili harcamayı silmek istediğinize emin misiniz?")
        if confirm:
            self.data.deleteexpense(self.del_index[0])
            self.updateexpenselist()
            self.updatestats()

    def updatestats(self):

        df = self.data.getexpense()
        total=self.data.totalexpense()
        self.total_label.config(text=f"Toplam Harcama: {total} TL")

        if not df.empty and "Price" in df.columns and len(df) > 0:
            max_price = df["Price"].max()
            min_price = df["Price"].min()
            self.min_max_label.config(
                text=f"En Yüksek: {max_price} TL / En Düşük: {min_price} TL"
            )
        else:
            self.min_max_label.config(text="En Yüksek / En Düşük: -")

        categories=df["Category"].unique()
        text_lines=[]
        for cat in categories:
            avg, max_price, min_price, total, count = self.data.getcategorystats(cat)
            if count>0:
                text = (
                    f"{cat} ->Toplam Harcama:{total} TL | Ortalama Harcama:{avg} TL | En Yüksek: {max_price} TL |"
                    f" En düşük:{min_price} TL | Harcama Adedi:{count}")
                text_lines.append(text)
        if not text_lines:
            final_text = "Henüz harcama bulunmuyor."
        else:
            final_text = "\n\n".join(text_lines)

        self.category_stats_label.config(text=final_text,justify="left")
        self.piechart()

    def piechart(self):

        df=self.data.getexpense()
        if df.empty or "Price" not in df.columns:
            return
        category_totals = df.groupby("Category")["Price"].sum()
        labels = category_totals.index
        sizes = category_totals.values
        if hasattr(self, "canvas"):
            self.canvas.get_tk_widget().destroy()

        fig, ax = plt.subplots(figsize=(4, 3.5), dpi=100)
        ax.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=90)
        ax.axis("equal")
        plt.tight_layout()

        self.canvas = FigureCanvasTkAgg(fig, master=self.right_panel)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(pady=10)

if __name__ == "__main__":
    expense_list_app = App()
