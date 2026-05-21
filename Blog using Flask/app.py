from flask import Flask, render_template, abort

app = Flask(__name__)

posts = [
    {
        "id": 1,
        "title": "Welcome to my Flask blog",
        "author": "Admin",
        "date": "May 21, 2026",
        "summary": "This is the first post of your new Flask blog.",
        "content": "<p>Welcome to your Flask blog. This simple project shows how to render templates, use routes, and display individual blog posts.</p>\n<p>You can expand this by adding a database, login system, and a post editor later.</p>",
    },
    {
        "id": 2,
        "title": "How to use this blog",
        "author": "Admin",
        "date": "May 21, 2026",
        "summary": "Learn how to open posts and improve the blog structure.",
        "content": "<p>Click a post title on the home page to read the full entry. You can also add more posts in the <code>posts</code> list inside <code>app.py</code>.</p>",
    },
]

@app.route("/")
def index():
    return render_template("index.html", posts=posts)

@app.route("/post/<int:post_id>")
def post_detail(post_id):
    post = next((post for post in posts if post["id"] == post_id), None)
    if post is None:
        abort(404)
    return render_template("post.html", post=post)

@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(debug=True)
