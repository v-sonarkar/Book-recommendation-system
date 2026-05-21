from flask import Flask, render_template, request
import pickle
import numpy as np
import difflib
import os
import logging

popular_df = pickle.load(open('popular.pkl','rb'))
pt = pickle.load(open('pt.pkl','rb'))
books = pickle.load(open('books.pkl','rb'))
similarity_scores = pickle.load(open('similarity_scores.pkl','rb'))

app = Flask(__name__)

# Configure basic logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.route('/')
def index():
    return render_template('index.html',
                           book_name = list(popular_df['Book-Title'].values),
                           author=list(popular_df['Book-Author'].values),
                           image=list(popular_df['Image-URL-M'].values),
                           votes=list(popular_df['num_ratings'].values),
                           rating=list(popular_df['avg_rating'].values)
                           )

@app.route('/recommend')
def recommend_ui():
    return render_template('recommend.html')

@app.route('/recommend_books',methods=['post'])
def recommend():
    user_input = request.form.get('user_input', '').strip()
    if not user_input:
        return render_template('recommend.html', message='Please enter a book title to search.')

    # Try exact match first, then fall back to a close match using difflib
    try:
        index = np.where(pt.index == user_input)[0][0]
        matched_title = pt.index[index]
        message = None
    except Exception:
        matches = difflib.get_close_matches(user_input, pt.index, n=1, cutoff=0.6)
        if matches:
            matched_title = matches[0]
            index = np.where(pt.index == matched_title)[0][0]
            message = f'Showing results for "{matched_title}" (matched from your input "{user_input}").'
            logger.info('"%s" matched to "%s"', user_input, matched_title)
        else:
            logger.info('No match found for "%s"', user_input)
            return render_template('recommend.html', message=f'No match found for "{user_input}". Try a different title.')

    similar_items = sorted(list(enumerate(similarity_scores[index])), key=lambda x: x[1], reverse=True)[1:5]

    data = []
    for i in similar_items:
        item = []
        temp_df = books[books['Book-Title'] == pt.index[i[0]]]
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Title'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Author'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Image-URL-M'].values))

        data.append(item)

    logger.info('Recommendations generated for "%s": %s', matched_title, [d[0] for d in data])

    return render_template('recommend.html', data=data, message=message)

if __name__ == '__main__':
    # Allow configuring host/port/debug via environment for production readiness
    host = os.environ.get('FLASK_RUN_HOST', '127.0.0.1')
    port = int(os.environ.get('FLASK_RUN_PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', '0') in ('1', 'true', 'True')
    app.run(host=host, port=port, debug=debug)