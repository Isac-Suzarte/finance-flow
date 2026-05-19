from datetime import datetime, timezone
from flask import Blueprint, abort, flash, redirect, render_template, request, url_for, jsonify
from flask_login import (current_user, login_required, login_user,
                         logout_user)
from app import db
from app.models import Expense, User

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def home():
    if current_user.is_authenticated:
        all_expenses = (
            Expense.query.filter_by(user_id=current_user.id)
            .order_by(Expense.date.desc())
            .all()
        )
        expenses = all_expenses[:10]
        total = sum(expense.amount for expense in all_expenses)
        now = datetime.now(timezone.utc)
        month_total = sum(
            expense.amount
            for expense in all_expenses
            if expense.date.year == now.year and expense.date.month == now.month
        )
        category_totals = {}
        for expense in all_expenses:
            category_totals.setdefault(expense.category, 0.0)
            category_totals[expense.category] += expense.amount

        return render_template(
            "dashboard.html",
            expenses=expenses,
            total=total,
            month_total=month_total,
            category_totals=category_totals,
        )

    return render_template("home.html")


@main_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.home"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm", "")

        if not username or not password or not confirm:
            flash("Preencha todos os campos.", "error")
        elif password != confirm:
            flash("As senhas não coincidem.", "error")
        elif User.query.filter_by(username=username).first():
            flash("Nome de usuário já existe.", "error")
        else:
            user = User(username=username)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            login_user(user)
            flash("Conta criada com sucesso! Bem-vindo.", "success")
            return redirect(url_for("main.home"))

    return render_template("register.html")


@main_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.home"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = User.query.filter_by(username=username).first()

        if user is None or not user.check_password(password):
            flash("Usuário ou senha inválidos.", "error")
        else:
            login_user(user)
            flash("Login realizado com sucesso.", "success")
            next_page = request.args.get("next")
            return redirect(next_page or url_for("main.home"))

    return render_template("login.html")


@main_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Você saiu da conta.", "info")
    return redirect(url_for("main.home"))


@main_bp.route("/profile")
@login_required
def profile():
    total = (
        db.session.query(db.func.count(Expense.id))
        .filter_by(user_id=current_user.id)
        .scalar()
    )
    return render_template("profile.html", total=total)


@main_bp.route("/settings", methods=["GET", "POST"])
@login_required
def settings():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm", "")

        if not username:
            flash("Nome de usuário não pode ficar vazio.", "error")
        elif username != current_user.username and User.query.filter_by(username=username).first():
            flash("Nome de usuário já existe.", "error")
        else:
            user = User.query.get(current_user.id)
            user.username = username
            if password:
                if password != confirm:
                    flash("As senhas não coincidem.", "error")
                    return render_template("settings.html")
                user.set_password(password)

            db.session.commit()
            flash("Configurações atualizadas.", "success")
            return redirect(url_for("main.profile"))

    return render_template("settings.html")


@main_bp.route("/delete_account", methods=["POST"])
@login_required
def delete_account():
    Expense.query.filter_by(user_id=current_user.id).delete()
    user = User.query.get(current_user.id)
    logout_user()
    db.session.delete(user)
    db.session.commit()
    flash("Conta removida.", "info")
    return redirect(url_for("main.home"))


@main_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_expense():
    if request.method == "POST":
        date_text = request.form.get("date")
        description = request.form.get("description", "")
        category = request.form.get("category", "")
        amount_text = request.form.get("amount", "0")

        if not date_text or not description or not category or not amount_text:
            return render_template(
                "add_expense.html",
                error="Preencha todos os campos",
                form=request.form,
            )

        expense_date = datetime.strptime(date_text, "%Y-%m-%d").date()
        amount = float(amount_text)

        expense = Expense(
            date=expense_date,
            description=description,
            category=category,
            amount=amount,
            user_id=current_user.id,
        )
        db.session.add(expense)
        db.session.commit()

        flash("Despesa adicionada com sucesso.", "success")
        return redirect(url_for("main.home"))

    return render_template("add_expense.html", form={})


@main_bp.route("/expense/<int:expense_id>/edit", methods=["GET", "POST"])
@login_required
def edit_expense(expense_id):
    expense = Expense.query.filter_by(id=expense_id, user_id=current_user.id).first()
    if expense is None:
        abort(404)

    if request.method == "POST":
        date_text = request.form.get("date")
        description = request.form.get("description", "")
        category = request.form.get("category", "")
        amount_text = request.form.get("amount", "0")

        if not date_text or not description or not category or not amount_text:
            return render_template(
                "edit_expense.html",
                error="Preencha todos os campos",
                form=request.form,
                expense=expense,
            )

        expense.date = datetime.strptime(date_text, "%Y-%m-%d").date()
        expense.description = description
        expense.category = category
        expense.amount = float(amount_text)
        db.session.commit()

        flash("Despesa atualizada com sucesso.", "success")
        return redirect(url_for("main.home"))

    form = {
        "date": expense.date.strftime("%Y-%m-%d"),
        "description": expense.description,
        "category": expense.category,
        "amount": f"{expense.amount:.2f}",
    }
    return render_template("edit_expense.html", form=form, expense=expense)


@main_bp.route("/expense/<int:expense_id>/delete", methods=["POST"])
@login_required
def delete_expense(expense_id):
    expense = Expense.query.filter_by(id=expense_id, user_id=current_user.id).first()
    if expense is None:
        abort(404)

    db.session.delete(expense)
    db.session.commit()
    flash("Despesa removida com sucesso.", "success")
    return redirect(url_for("main.home"))


@main_bp.route("/report")
@login_required
def report():
    expenses = (
        Expense.query.filter_by(user_id=current_user.id)
        .order_by(Expense.date.desc())
        .all()
    )
    categories = {}

    for expense in expenses:
        categories.setdefault(expense.category, 0.0)
        categories[expense.category] += expense.amount

    return render_template("report.html", categories=categories)


@main_bp.route('/report/data')
@login_required
def report_data():
    expenses = Expense.query.filter_by(user_id=current_user.id).all()
    categories = {}
    for e in expenses:
        categories.setdefault(e.category, 0.0)
        categories[e.category] += e.amount
    return jsonify(categories)
