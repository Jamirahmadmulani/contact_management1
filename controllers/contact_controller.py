from flask import Blueprint, render_template, request, redirect, url_for
from models.contact import Contact
from config.db import db
from sqlalchemy import or_

def create_blueprint():
    contact_bp = Blueprint('contact', __name__)

    @contact_bp.route('/')
    def index():
        
        page = int(request.args.get("page", 1))
        size = int(request.args.get("size", 5))
        search = request.args.get("search", "")

        
        query = Contact.query

        
        if search:
            query = query.filter(
                or_(
                    Contact.first_name.ilike(f"%{search}%"),
                    Contact.last_name.ilike(f"%{search}%"),
                    Contact.email.ilike(f"%{search}%"),
                    Contact.phone.like(f"%{search}%"),
                    Contact.address.ilike(f"%{search}%")
                )
            )

        total_records = query.count()

        
        offset = (page - 1) * size

        
        contacts = query.limit(size).offset(offset).all()

        return render_template(
            'index.html',
            contacts=contacts,
            page=page,
            size=size,
            total_records=total_records,
            search=search
        )
    @contact_bp.route('/add', methods=['GET', 'POST'])
    def add_contact():
        if request.method == 'POST':
            contact = Contact(
                first_name=request.form['first_name'],
                last_name=request.form['last_name'],
                email=request.form['email'],
                phone=request.form['phone'],
                address=request.form['address']
            )
            db.session.add(contact)
            db.session.commit()
            return redirect(url_for('contact.index'))
        return render_template('add_contact.html')

    @contact_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
    def edit_contact(id):
        contact = Contact.query.get_or_404(id)
        if request.method == 'POST':
            contact.first_name = request.form['first_name']
            contact.last_name = request.form['last_name']
            contact.email = request.form['email']
            contact.phone = request.form['phone']
            contact.address = request.form['address']
            db.session.commit()
            return redirect(url_for('contact.index'))
        return render_template('edit_contact.html', contact=contact)

    @contact_bp.route('/delete/<int:id>')
    def delete_contact(id):
        contact = Contact.query.get_or_404(id)
        db.session.delete(contact)
        db.session.commit()
        return redirect(url_for('contact.index'))

    return contact_bp