from flask import Flask, render_template, redirect,url_for
from flask_bootstrap import Bootstrap5
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, SelectField
from wtforms.validators import DataRequired, URL
import csv

app = Flask(__name__)
app.config['SECRET_KEY'] = '8BYkEfBA6O6donzWlSihBXox7C0sKR6b'
Bootstrap5(app)


class CafeForm(FlaskForm):
    cafe = StringField('Cafe name', validators=[DataRequired()])
    cafe_location = StringField('Cafe Location on google maps [URL]', validators=[DataRequired(), URL(message="Please enter a valid URL.")])
    opening_time = StringField('Opening time e.g. 8AM', validators=[DataRequired()])
    closing_time = StringField('Closing time e.g. 5PM', validators=[DataRequired()])
    wifi_choices = ['✘', '💪', '💪💪', '💪💪💪', '💪💪💪💪', '💪💪💪💪💪']
    wifi_rating = SelectField(
        'Wi-Fi Strength',
        choices=[(emoji, emoji) for emoji in wifi_choices],
        validators=[DataRequired()]
    )

    coffee_choices = ['✘', '☕', '☕☕', '☕☕☕', '☕☕☕☕', '☕☕☕☕☕']
    coffee_rating = SelectField(
        'Coffee Rating',
        choices=[(emoji, emoji) for emoji in coffee_choices],
        validators=[DataRequired()]
    )

    power_choices = ['✘', '🔌', '🔌🔌', '🔌🔌🔌', '🔌🔌🔌🔌', '🔌🔌🔌🔌🔌']
    power_rating = SelectField(
        'Power Socket Availability',
        choices=[(emoji, emoji) for emoji in power_choices],
        validators=[DataRequired()]
    )

    submit = SubmitField('Submit')

@app.route("/")
def home():
    return render_template("index.html")


@app.route('/add', methods=['GET', 'POST'])
def add_cafe():
    form = CafeForm()
    if form.validate_on_submit():
        with open("cafe-data.csv", "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([form.cafe.data, form.cafe_location.data, form.opening_time.data, form.closing_time.data, form.wifi_rating.data, form.coffee_rating.data,form.power_rating.data])
        return redirect(url_for('cafes'))
    return render_template('add.html', form=form)


@app.route('/cafes')
def cafes():
    with open('cafe-data.csv', newline='', encoding='utf-8') as csv_file:
        csv_data = csv.reader(csv_file, delimiter=',')
        list_of_rows = []
        for row in csv_data:
            list_of_rows.append(row)
    return render_template('cafes.html', cafes=list_of_rows)


if __name__ == '__main__':
    app.run(debug=True)
