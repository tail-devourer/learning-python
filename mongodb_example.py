from mongoengine import (
    connect,
    Document,
    EmbeddedDocument,
    EmbeddedDocumentField,
    StringField,
    ListField,
    ReferenceField,
    CASCADE
)

connect("blog")

class User(Document):
    first_name = StringField(max_length=50)
    last_name = StringField(max_length=50)
    email = StringField(required=True)

class Comment(EmbeddedDocument):
    content = StringField()

class Post(Document):
    title = StringField(max_length=128, required=True)
    author = ReferenceField(User, reverse_delete_rule=CASCADE)
    comments = ListField(EmbeddedDocumentField(Comment))
    meta = {"allow_inheritance": True}

class TextPost(Post):
    content = StringField()

sam = User(first_name="Sanjangeet", last_name="Singh", email="singhsanjangeet71@gmail.com").save()

post1 = TextPost(title="Post Title 1", author=sam)
post1.content = "Post Content 1"
post1.save()

post2 = TextPost(title="Post Title 2", author=sam)
post2.content = "Post Content 2"
post2.save()

for post in TextPost.objects:
    print(post.content)
