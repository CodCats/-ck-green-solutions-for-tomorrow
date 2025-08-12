from flask import Flask, render_template, redirect, url_for, flash, request
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'votre_cle_secrete'  # Changez cela pour une clé secrète sécurisée

# Configuration de Flask-Login
login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

# Modèle utilisateur
class User(UserMixin):
    def __init__(self, id):
        self.id = id

# Gestionnaire de chargement de l'utilisateur
@login_manager.user_loader
def load_user(user_id):
    # Chargez l'utilisateur à partir de votre base de données
    pass

# Route pour l'inscription
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        hashed_password = generate_password_hash(password, method='sha256')

        # Sauvegardez l'utilisateur dans votre base de données
        flash('Inscription réussie !')
        return redirect(url_for('login'))

    return render_template('register.html')

# Route pour la connexion
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # Vérifiez l'utilisateur dans votre base de données
        # if user and check_password_hash(user.password, password):
        #     login_user(user)
        #     return redirect(url_for('dashboard'))

        flash('Identifiants invalides')
        return redirect(url_for('login'))

    return render_template('login.html')

# Route pour la déconnexion
@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

# Route protégée
@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', user=current_user)

if __name__ == '__main__':
    app.run(debug=True)
# Maintenant le code va etre pour les boutons register, login