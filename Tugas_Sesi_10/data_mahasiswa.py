data_mahasiswa = []

for i in range(3):
    print("Masukkan data mahasiswa ke-", i+1)
    nim = input("NIM: ")
    nama = input("Nama: ")
    nilai = input("Nilai: ")
    mhs = {"nim": nim, "nama": nama, "nilai": nilai}
    data_mahasiswa.append(mhs)

print("===== DATA MAHASISWA =====")
for i in range(len(data_mahasiswa)):
    print("Mahasiswa", i+1)
    print("NIM :", data_mahasiswa[i]["nim"])
    print("Nama :", data_mahasiswa[i]["nama"])
    print("Nilai :", data_mahasiswa[i]["nilai"])