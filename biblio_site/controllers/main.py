from odoo import http
from odoo.http import request


class BiblioSite(http.Controller):

    # Page /livres : la liste des livres publiés, visible par tout le monde
    @http.route('/livres', type='http', auth='public', website=True)
    def livres(self, **kw):
        # sudo() : un visiteur n'a aucun droit sur biblio.web.book,
        # donc on lit en "super-utilisateur", MAIS on filtre nous-mêmes
        # pour ne garder que les livres publiés.
        books = request.env['biblio.web.book'].sudo().search([('is_published', '=', True)])
        return request.render('biblio_site.livres_liste', {'books': books})

    # Page /livres/<id> : la fiche d'un livre
    @http.route('/livres/<int:book_id>', type='http', auth='public', website=True)
    def livre(self, book_id, **kw):
        # exists() : renvoie un enregistrement vide si l'id n'existe pas
        book = request.env['biblio.web.book'].sudo().browse(book_id).exists()
        # livre inexistant OU non publié -> page 404
        if not book or not book.is_published:
            return request.not_found()
        return request.render('biblio_site.livre_detail', {'book': book})
