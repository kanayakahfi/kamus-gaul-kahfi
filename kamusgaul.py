meme_dict = {
            "CRINGE": "Sesuatu yang sangat aneh atau memalukan",
            "LOL": "Tanggapan umum terhadap sesuatu yang lucu",
            "OTW": "Menuju suatu tempat",
            "SHEESH" : "sedikit ketidaksetujuan"
            }

while True:
    word = input("masukkan kata gaul yang tidak dimengerti:")
    if word.upper()in meme_dict.keys():
        print(meme_dict[word.upper()])
    else:
        print('kata tersebut tidak ada')
