from flask import Flask, jsonify, request

app = Flask(__name__)

mahasiswa = [
    {"id": 1, "nama": "Budi", "nim": "152024001", "jurusan": "Informatika"},
    {"id": 2, "nama": "Sari", "nim": "152024002", "jurusan": "Informatika"},
]


def cari_mahasiswa(id_mhs):
    for mhs in mahasiswa:
        if mhs["id"] == id_mhs:
            return mhs
    return None


@app.route("/mahasiswa", methods=["GET"])
def semua_mahasiswa():
    return jsonify(mahasiswa), 200


@app.route("/mahasiswa/<int:id_mhs>", methods=["GET"])
def satu_mahasiswa(id_mhs):
    mhs = cari_mahasiswa(id_mhs)
    if mhs is None:
        return jsonify({"pesan": "Data mahasiswa tidak ditemukan"}), 404
    return jsonify(mhs), 200


@app.route("/mahasiswa", methods=["POST"])
def tambah_mahasiswa():
    data = request.get_json(silent=True) or {}
    nama = str(data.get("nama", "")).strip()
    nim = str(data.get("nim", "")).strip()
    jurusan = str(data.get("jurusan", "Informatika")).strip() or "Informatika"

    if not nama or not nim:
        return jsonify({"pesan": "Nama dan NIM wajib diisi"}), 400

    next_id = max([m["id"] for m in mahasiswa], default=0) + 1
    data_baru = {
        "id": next_id,
        "nama": nama,
        "nim": nim,
        "jurusan": jurusan,
    }
    mahasiswa.append(data_baru)
    return jsonify(data_baru), 201


@app.route("/mahasiswa/<int:id_mhs>", methods=["PUT"])
def perbarui_mahasiswa(id_mhs):
    mhs = cari_mahasiswa(id_mhs)
    if mhs is None:
        return jsonify({"pesan": "Data mahasiswa tidak ditemukan"}), 404

    data = request.get_json(silent=True) or {}
    if "nama" in data and str(data["nama"]).strip():
        mhs["nama"] = str(data["nama"]).strip()
    if "nim" in data and str(data["nim"]).strip():
        mhs["nim"] = str(data["nim"]).strip()
    if "jurusan" in data and str(data["jurusan"]).strip():
        mhs["jurusan"] = str(data["jurusan"]).strip()

    return jsonify(mhs), 200


@app.route("/mahasiswa/<int:id_mhs>", methods=["DELETE"])
def hapus_mahasiswa(id_mhs):
    mhs = cari_mahasiswa(id_mhs)
    if mhs is None:
        return jsonify({"pesan": "Data mahasiswa tidak ditemukan"}), 404

    mahasiswa.remove(mhs)
    return jsonify({"pesan": "Data mahasiswa berhasil dihapus"}), 200


if __name__ == "__main__":
    app.run(debug=True)