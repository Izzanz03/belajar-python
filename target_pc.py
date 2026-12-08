simpanan = int(input("Masukkan jumlah simpanan anda: "))
harga_pc = 13000
if simpanan >= harga_pc:
    print("Selamat! Anda dapat membeli pc idaman anda!")
    print(f"Baki duit anda adalah {simpanan - harga_pc}.")
else:
    print(f"Maaf, simpanan anda tidak mencukupi. Anda memerlukan lagi {harga_pc - simpanan} untuk mewujudkan impian anda.")