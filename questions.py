# questions.py

LOGIC_QUESTIONS = [
    {
        "id": 1,
        "question": "T lebih tua dari K. C lebih tua dari T. K lebih tua dari C. Jika pernyataan satu dan dua benar, maka pernyataan ketiga adalah...",
        "options": ["Benar", "Salah", "Tidak dapat ditentukan"],
        "answer": "Salah",
        "explanation": "Pernyataan 1 menyatakan T > K. Pernyataan 2 menyatakan C > T. Jika digabungkan, urutan dari yang tertua adalah C > T > K (C lebih tua dari K). Pernyataan 3 menyatakan K > C, yang mana bertolak belakang (kontradiksi) dengan kesimpulan tersebut. Jadi, pernyataan ketiga pasti Salah."
    },
    {
        "id": 2,
        "question": "Berapakah hasil dari penjumlahan 3 kuadrat + 4 kuadrat + 5 kuadrat sampai 7 kuadrat?",
        "options": ["125", "130", "135", "140"],
        "answer": "135",
        "explanation": "Perhitungannya adalah melakukan kuadrat pada tiap bilangan lalu menjumlahkannya: 3^2 + 4^2 + 5^2 + 6^2 + 7^2 = 9 + 16 + 25 + 36 + 49 = 135."
    },
    {
        "id": 3,
        "question": "Empat film (A, B, C, D) tayang 4 hari seminggu. Kamis dan Minggu tidak ada film. A tayang Rabu, C tayang Sabtu. B bukan film pertama yang tayang di awal minggu. C dan D tidak pernah tayang berurutan. Jika ada film di hari Senin, film apakah itu?",
        "options": ["Film A", "Film B", "Film C", "Film D"],
        "answer": "Film D",
        "explanation": "Hari tayang yang tersedia setelah dikurangi Kamis dan Minggu adalah Senin, Selasa, Rabu, Sabtu. A=Rabu, C=Sabtu. Tersisa hari Senin & Selasa untuk film B & D. Karena B bukan film pertama (tidak boleh Senin), maka B=Selasa. Otomatis, film yang tayang hari Senin adalah D. Kondisi C dan D tidak berurutan juga terpenuhi (Senin dan Sabtu)."
    },
    {
        "id": 4,
        "question": "Ada 10 orang berdiskusi, minimal 4 orang tidak duduk. Diketahui A duduk, B duduk, C dan H duduk bersama, E berseberangan dengan G, Saya berseberangan dengan J, F menemani C, dan D tidak pernah duduk. Berapakah jumlah maksimal orang yang dapat duduk?",
        "options": ["4 orang", "5 orang", "6 orang", "7 orang"],
        "answer": "5 orang",
        "explanation": "Dari syarat awal (10 orang, minimal 4 tidak duduk), maka maksimal yang boleh duduk adalah 6 orang. Berdasarkan kondisi: A, B, C, H, dan F (5 orang) harus duduk. Tersisa 1 slot kosong untuk memenuhi kuota maksimal 6 orang. Namun, sisa peserta yang ada harus duduk berpasangan karena aturan berseberangan (E-G atau Saya-J). Jika satu pasangan dimasukkan, total duduk menjadi 7 orang (melanggar syarat minimal 4 berdiri). Jadi, slot ke-6 tidak bisa diisi. Maksimal orang duduk adalah 5 orang."
    },
    {
        "id": 5,
        "question": "Tentukan huruf kelanjutan untuk melengkapi deret berikut: LZS, MTQ, NOO, (?), PHK, QGL",
        "options": ["OKM", "OKN", "PLM", "PKM"],
        "answer": "OKM",
        "explanation": "Deret dipecah per posisi huruf. Huruf ke-1: L, M, N, (O), P, Q (pola +1 abjad). Huruf ke-2: Z, T, O, (K), H, G (pola mundur -6, -5, -4, -3, -1). Huruf ke-3: S, Q, O, (M), K, L (pola mundur -2, -2, -2, -2, lalu diakhiri +1). Gabungannya membentuk kata OKM."
    },
    {
        "id": 6,
        "question": "Berdasarkan aturan penjadwalan film pada soal nomor 3 (A=Rabu, C=Sabtu, B bukan di Senin, C & D tidak berurutan), ada berapa banyak kemungkinan pengaturan jadwal film yang valid?",
        "options": ["1 kemungkinan", "2 kemungkinan", "3 kemungkinan", "4 kemungkinan"],
        "answer": "1 kemungkinan",
        "explanation": "Karena posisi A (Rabu) dan C (Sabtu) sudah dikunci, tersisa hari Senin dan Selasa untuk film B dan D. Berdasarkan aturan bahwa B tidak boleh di hari pertama (Senin), maka hari Senin mutlak harus diisi oleh D, dan Selasa diisi oleh B. Tidak ada variasi atau kombinasi lain yang memenuhi syarat, sehingga hanya ada 1 kemungkinan jadwal yang valid."
    },
    {
        "id": 7,
        "question": "Seseorang berjalan ke arah selatan sejauh 20 meter, kemudian belok kiri 10 meter, belok kiri lagi 10 meter, dan terakhir belok kiri sejauh 10 meter. Berapakah jarak orang tersebut sekarang dari titik awal?",
        "options": ["0 meter", "10 meter", "20 meter", "30 meter"],
        "answer": "10 meter",
        "explanation": "Jika disimulasikan, pergerakan ke selatan sejauh 20 m lalu disusul tiga kali belok kiri masing-masing 10 m (ke timur, utara, lalu barat) akan membentuk jalur seperti huruf U. Belok kiri terakhir membawa orang tersebut kembali sejajar secara vertikal dengan titik awal, namun posisinya tertahan 10 meter di sebelah selatan dari posisi semula (20m - 10m = 10m)."
    },
    {
        "id": 8,
        "question": "Suami dari ibunya memiliki 2 orang anak. Salah satu dari anak tersebut adalah laki-laki. Apakah hubungan anak laki-laki tersebut dengan 'dia'?",
        "options": ["Ayah", "Paman", "Saudara laki-laki atau dirinya sendiri", "Sepupu"],
        "answer": "Saudara laki-laki atau dirinya sendiri",
        "explanation": "Suami dari ibunya adalah Ayahnya. Ayah tersebut memiliki 2 anak (salah satunya adalah 'dia'). Jika anak yang lain atau salah satu dari 2 anak itu adalah laki-laki, maka status anak laki-laki tersebut bagi 'dia' adalah sebagai saudara kandung laki-laki, atau bisa jadi merujuk pada diri 'dia' sendiri jika 'dia' adalah seorang laki-laki."
    },
    {
        "id": 9,
        "question": "Seseorang berjalan 15 meter ke arah barat, kemudian belok kiri sejauh 10 meter, lalu belok kanan sejauh 18 meter. Ke arah manakah orang tersebut menghadap sekarang?",
        "options": ["Utara", "Selatan", "Barat", "Timur"],
        "answer": "Barat",
        "explanation": "Mari kita lacak arah hadapnya: Pertama ke barat (menghadap Barat). Belok kiri mengubah arahnya menuju ke arah Selatan (menghadap Selatan). Terakhir, belok kanan dari arah selatan akan memutar tubuhnya kembali menuju ke arah Barat. Jadi, arah pergerakan terakhirnya adalah ke Barat."
    },
    {
        "id": 10,
        "question": "Seseorang berjalan 3 meter ke arah selatan, lalu belok kiri dan berjalan sejauh 6 meter. Jika dilihat dari titik awal, ke arah manakah posisi orang tersebut sekarang?",
        "options": ["Barat Daya", "Tenggara", "Timur Laut", "Barat Laut"],
        "answer": "Tenggara",
        "explanation": "Dari titik awal, pergerakan 3 meter ke selatan mengarah ke bawah, lalu belok kiri sejauh 6 meter mengarah ke timur (kanan). Posisi koordinat akhirnya berada di sebelah bawah-kanan dari posisi semula, yang dalam kompas mata angin merupakan arah Tenggara."
    },
    {
        "id": 11,
        "question": "A, S, H, P, dan HR duduk bersebelahan menghadap utara. S dan HR duduk bersebelahan. S berada di posisi kedua di sebelah kiri H. H berada di posisi ketiga di sebelah kanan P dan H tidak berada di ujung barisan. Berapa banyak orang yang duduk di antara A dan H?",
        "options": ["Tidak ada (0 orang)", "1 orang", "2 orang", "3 orang"],
        "answer": "Tidak ada (0 orang)",
        "explanation": "Berdasarkan petunjuk, H berjarak 3 kursi dari P dan tidak di ujung, sehingga P=kursi 1 dan H=kursi 4. S berada 2 langkah di kiri H, sehingga S=kursi 2. HR bersebelahan dengan S, tersisa kursi 3 (karena kursi 1 diisi P), sehingga HR=kursi 3. Kursi terakhir (kursi 5) otomatis diisi oleh A. Karena urutannya P-S-HR-H-A, maka A dan H duduk tepat bersebelahan tanpa ada orang di antara mereka."
    }
]

PROGRAMMING_QUESTIONS = [
    {
        "id": 1,
        "question": "Diberikan potongan kode berikut:\na = 2\nb = 1\nc = a + b / (a + b)\nBerapakah nilai dari variabel c?",
        "options": ["1.0", "2.0", "2.3333...", "3.0"],
        "answer": "2.3333...",
        "explanation": "Berdasarkan aturan prioritas operator (operator precedence), operasi di dalam tanda kurung (a + b) akan dieksekusi terlebih dahulu sehingga menghasilkan nilai 3. Selanjutnya, operasi pembagian b / 3 dilakukan (1 / 3 = 0.3333...). Terakhir, hasil pembagian tersebut ditambahkan dengan nilai a (2 + 0.3333... = 2.3333...)."
    },
    {
        "id": 2,
        "question": "Di bawah ini merupakan algoritma manipulasi nilai variabel:\na = 5\nb = 3\na = a + b\nb = a - b\na = a - b\nApakah tujuan utama dari serangkaian operasi aritmatika di atas?",
        "options": [
            "Menghitung nilai rata-rata variabel",
            "Menukar nilai antara variabel a dan b (Swapping)",
            "Menggandakan nilai variabel b",
            "Mereset kedua nilai variabel menjadi nol"
        ],
        "answer": "Menukar nilai antara variabel a dan b (Swapping)",
        "explanation": "Serangkaian operasi tersebut merupakan trik algoritma 'Swapping Without Temporary Variable'. Mula-mula 'a' menampung jumlah total keduanya (8). Baris kedua 'b = 8 - 3' menjadikan nilai b = 5 (mengambil nilai asli a). Baris ketiga 'a = 8 - 5' menjadikan nilai a = 3 (mengambil nilai asli b). Hasil akhirnya nilai kedua variabel saling bertukar posisi."
    },
    {
        "id": 3,
        "question": "Perhatikan pseudocode fungsi berikut:\nif val % 2 == 0 then\n    Print A\nelse\n    Print B\nendif\nKapan fungsi tersebut akan mencetak output 'A'?",
        "options": [
            "Ketika variabel val bernilai ganjil",
            "Ketika variabel val bernilai genap",
            "Ketika variabel val bernilai negatif",
            "Ketika variabel val bernilai nol saja"
        ],
        "answer": "Ketika variabel val bernilai genap",
        "explanation": "Operator '%' adalah Modulo (sisa hasil bagi). Ekspresi 'val % 2 == 0' memeriksa apakah variabel val jika dibagi dengan angka 2 tidak menyisakan nilai apa pun (sisa = 0). Kondisi ini merupakan sifat matematis dari bilangan genap. Oleh karena itu, jika val bernilai genap, fungsi akan mengeksekusi blok if dan mencetak 'A'."
    },
    {
        "id": 4,
        "question": "Diberikan spesifikasi fungsi logika berikut:\n- Jika input = 5, cetak '5'\n- Jika input = bilangan genap (misal 2), kembalikan 'Even'\n- Jika input = bilangan ganjil (misal 1), kembalikan 'Odd'\nKomentar dokumentasi (docstring) manakah yang paling akurat untuk menggambarkan fungsi tersebut?",
        "options": [
            "Fungsi untuk mencari nilai faktorial angka",
            "Fungsi pemeriksa sifat angka (Number Property Checker)",
            "Fungsi enkripsi biner string",
            "Fungsi pengurutan deret (Sorting)"
        ],
        "answer": "Fungsi pemeriksa sifat angka (Number Property Checker)",
        "explanation": "Aturan logika di atas memeriksa kondisi/properti dari angka yang dimasukkan. Fungsi mendeteksi apakah angka tersebut memiliki karakteristik spesifik (bernilai 5) atau mendeteksi sifat matematis umumnya berupa klasifikasi bilangan genap (Even) dan bilangan ganjil (Odd)."
    },
    {
        "id": 5,
        "question": "Manakah di antara potongan kode Python berikut yang akan menghasilkan output deret angka '34567' tanpa spasi?",
        "options": [
            "for i in range(3, 7): print(i)",
            "for i in range(3, 8): print(i, end='')",
            "for i in range(3, 7): print(i, end='')",
            "for i in range(3, 8): print(i)"
        ],
        "answer": "for i in range(3, 8): print(i, end='')",
        "explanation": "Fungsi range(3, 8) di Python akan menghasilkan urutan iterasi bilangan bulat mulai dari indeks awal (3) hingga sebelum batas akhir (berhenti di 7). Parameter end='' pada fungsi print() berfungsi untuk menghilangkan karakter baris baru default (newline), sehingga seluruh output angka dicetak berurutan secara horizontal tanpa spasi."
    },
    {
        "id": 6,
        "question": "Perhatikan potongan kode Python berikut:\nnumbers = [1, 2, 3, 4, 5]\nresult = 0\nfor number in numbers:\n    result = result + number\nprint(result)\nApakah output yang dicetak oleh program di atas?",
        "options": ["5", "10", "15", "012345"],
        "answer": "15",
        "explanation": "Kode ini menggunakan perulangan 'for-in' untuk menjumlahkan setiap elemen numerik di dalam list 'numbers' ke dalam variabel 'result'. Setiap iterasi menambahkan satu angka (0+1+2+3+4+5). Setelah perulangan selesai, baris terakhir mencetak nilai kumulatif akhir dari variabel result, yaitu 15."
    },
    {
        "id": 7,
        "question": "Perhatikan potongan algoritma perulangan berikut:\ncount = 10\nwhile count < 20:\n    print(count)\n    count = count + 2\nBerapakah total frekuensi (berapa kali) perulangan tersebut akan berjalan sebelum akhirnya berhenti?",
        "options": ["4 kali", "5 kali", "10 kali", "Perulangan tidak pernah berhenti (infinite loop)"],
        "answer": "5 kali",
        "explanation": "Variabel 'count' dimulai dari angka 10 dan bertambah 2 poin di setiap putaran (10, 12, 14, 16, 18). Ketika nilai count mencapai angka 20, evaluasi kondisi syarat 'count < 20' (20 < 20) akan menghasilkan nilai False sehingga perulangan langsung dihentikan. Total iterasi yang berhasil dieksekusi adalah sebanyak 5 kali."
    },
    {
        "id": 8,
        "question": "Diberikan potongan kode percabangan logika berikut:\nscore = 200\nif score >= 200:\n    print('discount')\nelse:\n    print('not discount')\nApakah output dari kode pemrograman tersebut?",
        "options": ["discount", "not discount", "Error", "Tidak mencetak apa pun"],
        "answer": "discount",
        "explanation": "Operator '>=' berarti 'lebih besar dari atau sama dengan'. Karena variabel score bernilai tepat 200, kondisi evaluasi pada statement 'score >= 200' bernilai Benar (True). Akibatnya, blok kode di dalam if akan dieksekusi, yang mencetak teks 'discount' ke layar."
    },
    {
        "id": 9,
        "question": "Perhatikan pseudocode fungsi berikut:\nfunction hitung_data():\n    a = 7\n    b = 5\n    print(a + b)\nend function\na = 5\nJika fungsi hitung_data() dipanggil, berapakah nilai penjumlahan yang dicetak?",
        "options": ["10", "12", "5", "Error karena duplikasi variabel a"],
        "answer": "12",
        "explanation": "Ini berkaitan dengan konsep Variable Scope (Lingkup Variabel). Variabel 'a' dan 'b' di dalam fungsi bersifat lokal. Perubahan nilai 'a = 5' di luar fungsi merupakan variabel lingkup global/berbeda dan tidak memengaruhi nilai variabel lokal 'a' di dalam fungsi yang tetap bernilai 7. Maka operasi di dalam fungsi menghasilkan 7 + 5 = 12."
    },
    {
        "id": 10,
        "question": "Perhatikan alur algoritma case-sensitive berikut:\nm = 9\nn = 6\nm = m + 1\nN = n - 1\nm = m + n\nif m > n:\n    print(m)\nelse:\n    print(n)\nApakah hasil output dari program percabangan di atas?",
        "options": ["5", "6", "15", "16"],
        "answer": "16",
        "explanation": "Mari lakukan pelacakan nilai: Pertama m=9, n=6. Baris berikutnya m=9+1=10. Baris selanjutnya N=6-1=5 (variabel N kapital berbeda dengan n kecil). Baris berikutnya m=10+n=10+6=16. Ketika mengevaluasi kondisi 'if m > n' (16 > 6), hasilnya adalah True (Benar). Oleh karena itu, program mencetak nilai m yaitu 16."
    },
    {
        "id": 11,
        "question": "Dalam paradigma Pemrograman Berorientasi Objek (OOP), konsep mendefinisikan beberapa metode yang memiliki nama sama namun dengan parameter/signature yang berbeda disebut dengan...",
        "options": ["Method Overriding", "Method Overloading", "Encapsulation", "Inheritance"],
        "answer": "Method Overloading",
        "explanation": "Method Overloading terjadi ketika kelas memiliki beberapa metode dengan nama yang sama, tetapi parameter pembentuknya berbeda (baik jumlah parameter, urutan, maupun tipe datanya). Konsep ini merupakan bagian dari Static Polymorphism (Compile-time)."
    },
    {
        "id": 12,
        "question": "Access modifier manakah di dalam OOP yang membatasi hak akses metode atau member data sehingga HANYA dapat diakses dari dalam kelas tempat mereka dideklarasikan?",
        "options": ["public", "protected", "private", "default/package"],
        "answer": "private",
        "explanation": "Keyword 'private' digunakan untuk menyembunyikan data (inkapsulasi). Member data atau fungsi yang diberi modifier private mutlak terisolasi dan hanya bisa dipanggil atau dimodifikasi oleh instruksi internal kelas tersebut, eksternal maupun kelas turunan tidak bisa mengaksesnya."
    },
    {
        "id": 13,
        "question": "Perhatikan potongan skenario deklarasi array berikut:\narr = [1, 2, 3, 4, 5]\nprint(arr[5])\nApakah yang akan terjadi saat baris pencetakan kode tersebut dieksekusi?",
        "options": ["Mencetak angka 5", "Mencetak angka 0", "Menghasilkan Error / Index Out of Bounds", "Mencetak nilai kosong (None)"],
        "answer": "Menghasilkan Error / Index Out of Bounds",
        "explanation": "Hampir semua bahasa pemrograman menerapkan sistem indeks berbasis nol (zero-based indexing). Array dengan 5 elemen memiliki rentang indeks valid dari 0 hingga 4. Mengakses arr[5] berarti mencoba mengambil elemen keenam yang posisinya berada di luar jangkauan alokasi memori array, memicu runtime exception."
    }
]