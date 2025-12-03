from flask import Flask, render_template, request, redirect, url_for
from database import get_db_connection

app = Flask(__name__)


# Rota principal (Menu)
@app.route("/")
def index():
    return render_template("menu.html")


# --- ROTAS DE PACIENTE (CRUD COMPLETO) ---


@app.route("/cadpaciente", methods=["GET", "POST"])
def cadastro():
    conn = get_db_connection()
    cursor = conn.cursor()

    # Busca os planos para o select do formulário
    cursor.execute("SELECT codPlano, nome FROM planosaude")
    planos = cursor.fetchall()

    if request.method == "POST":
        nome = request.form["nome"].strip()
        cpf = request.form["cpf"].strip()
        dataNasc = request.form["dataNasc"]
        codPlano = request.form["codPlano"]

        try:
            cursor.execute(
                "INSERT INTO paciente (nome, cpf, dataNasc, codPlano) VALUES (%s, %s, %s, %s)",
                (nome, cpf, dataNasc, codPlano),
            )
            conn.commit()
            mensagem = "Paciente cadastrado com sucesso!"
        except Exception as e:
            conn.rollback()
            mensagem = f"Erro ao cadastrar: {str(e)}"
        finally:
            conn.close()
            return render_template(
                "cadpaciente.html", mensagem_sucesso=mensagem, planos_saude=planos
            )

    conn.close()
    return render_template("cadpaciente.html", planos_saude=planos)


@app.route("/consulta")
def consulta():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Selecionamos o ID (p.codpac) para que os botões de editar/excluir saibam qual paciente alterar
        cursor.execute(
            """
            SELECT p.codpac, p.nome, p.cpf, p.dataNasc, ps.nome as nome_plano
            FROM paciente p 
            LEFT JOIN planosaude ps ON p.codPlano = ps.codPlano
        """
        )
        pacientes = cursor.fetchall()

        conn.close()
        return render_template("consulta.html", pacientes=pacientes)
    except Exception as e:
        return render_template("consulta.html", mensagem_erro=f"Erro: {str(e)}")


# NOVA ROTA: Excluir Paciente
@app.route("/excluir_paciente/<int:id>")
def excluir_paciente(id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM paciente WHERE codpac = %s", (id,))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Erro ao excluir: {e}")
    return redirect(url_for("consulta"))


# NOVA ROTA: Editar Paciente
@app.route("/editar_paciente/<int:id>", methods=["GET", "POST"])
def editar_paciente(id):
    conn = get_db_connection()
    cursor = conn.cursor()

    # Se clicou em Salvar (POST)
    if request.method == "POST":
        nome = request.form["nome"]
        cpf = request.form["cpf"]
        dataNasc = request.form["dataNasc"]
        codPlano = request.form["codPlano"]

        try:
            cursor.execute(
                """
                UPDATE paciente 
                SET nome=%s, cpf=%s, dataNasc=%s, codPlano=%s 
                WHERE codpac=%s
            """,
                (nome, cpf, dataNasc, codPlano, id),
            )
            conn.commit()
        except Exception as e:
            conn.rollback()
            print(f"Erro ao editar: {e}")
        finally:
            conn.close()
            return redirect(url_for("consulta"))

    # Se apenas abriu a página (GET), carrega os dados atuais para preencher o formulário
    cursor.execute("SELECT * FROM paciente WHERE codpac = %s", (id,))
    paciente = cursor.fetchone()

    cursor.execute("SELECT codPlano, nome FROM planosaude")
    planos = cursor.fetchall()

    conn.close()
    return render_template(
        "editar_paciente.html", paciente=paciente, planos_saude=planos
    )


# --- OUTRAS ROTAS (Médico, Plano, Especialidade) ---


@app.route("/cadplano", methods=["GET", "POST"])
def cadplano():
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO planosaude (nome) VALUES (%s)", (nome,))
        conn.commit()
        conn.close()
        return render_template("cadplano.html", mensagem_sucesso="Plano cadastrado!")
    return render_template("cadplano.html")


@app.route("/cadespec", methods=["GET", "POST"])
def cadespec():
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO especialidade (nome) VALUES (%s)", (nome,))
        conn.commit()
        conn.close()
        return render_template(
            "cadespec.html", mensagem_sucesso="Especialidade cadastrada!"
        )
    return render_template("cadespec.html")


@app.route("/cadmedico", methods=["GET", "POST"])
def cadmedico():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT codespec, nome FROM especialidade")
    especialidades = cursor.fetchall()

    if request.method == "POST":
        nome = request.form["nome"]
        crm = request.form["CRM"]
        codespec = request.form["codespec"]
        cursor.execute(
            "INSERT INTO medico (nome, CRM, codespec) VALUES (%s, %s, %s)",
            (nome, crm, codespec),
        )
        conn.commit()
        conn.close()
        return render_template(
            "cadmedico.html",
            espec=especialidades,
            mensagem_sucesso="Médico cadastrado!",
        )

    conn.close()
    return render_template("cadmedico.html", espec=especialidades)


if __name__ == "__main__":
    app.run(debug=True)
