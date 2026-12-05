from flask import Flask, jsonify, request

app = Flask(__name__)

mahasiswa = [
    {"id": 1, "nama": "Budi", "nim": "152024001", "jurusan": "Informatika"},
    {"id": 2, "nama": "Sari", "nim": "152024002", "jurusan": "Informatika"},
]


@app.route("/mahasiswa", methods=["GET"])
def semua_mahasiswa():
    return jsonify(mahasiswa), 200


@app.route("/mahasiswa/<int:id_mhs>", methods=["GET"])
def satu_mahasiswa(id_mhs):
    for mhs in mahasiswa:
        if mhs["id"] == id_mhs:
            return jsonify(mhs), 200
    return jsonify({"pesan": "Data mahasiswa tidak ditemukan"}), 404


if __name__ == "__main__":
    app.run(debug=True)