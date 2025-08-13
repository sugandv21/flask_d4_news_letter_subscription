from flask import Flask, render_template, flash, redirect, url_for
from forms import LoginForm, NewsletterForm

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'

@app.route('/')
def home():
    return render_template('layout/home.html')

@app.route('/subscribe', methods=['GET', 'POST'])
def subscribe():
    form = NewsletterForm()
    if form.validate_on_submit():
        name = form.name.data
        email = form.email.data
        frequency = form.frequency.data
        flash('Subscribed successfully!', 'success')
        return redirect(url_for('home'))
    return render_template('layout/subscribe.html', form=form)

if __name__ == '__main__':
    app.run(debug=False)

