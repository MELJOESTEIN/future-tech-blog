import frappe


@frappe.whitelist(allow_guest=True)
def get_published_articles():
    # On récupère les articles
    articles = frappe.get_all(
        "Tech Article",
        fields=[
            "name",
            "title",
            "route",
            "cover_image",
            "abstract",
            "published_date",
            "category",
            "author",
            "tags",
        ],
        filters={"status": "Published"},
        order_by="published_date desc",
    )

    # On remplace les IDs par les vrais noms pour l'affichage
    for a in articles:
        if a.get("author"):
            # On récupère le Full Name de l'auteur
            a["author_name"] = (
                frappe.db.get_value("Tech Author", a["author"], "full_name")
                or a["author"]
            )
        if a.get("category"):
            # On s'assure que la catégorie est lisible (ID ou Name)
            a["category_name"] = a["category"]

    return articles


@frappe.whitelist(allow_guest=True)
def get_article_details(route):
    # 1. On cherche d'abord le 'name' (ID) de l'article qui correspond à cette route
    article_name = frappe.db.get_value("Tech Article", {"route": route}, "name")

    if not article_name:
        frappe.throw("Article non trouvé", frappe.DoesNotExistError)

    # 2. On récupère le document complet
    # ignore_permissions=True est souvent nécessaire pour les Guest sur get_doc
    doc = frappe.get_doc("Tech Article", article_name)
    article_dict = doc.as_dict()

    # 3. On résout les noms pour le détail
    if article_dict.get("author"):
        article_dict["author_name"] = (
            frappe.db.get_value("Tech Author", article_dict["author"], "full_name")
            or article_dict["author"]
        )

    return article_dict
