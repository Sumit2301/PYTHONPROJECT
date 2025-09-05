// Home/static/Home/js/product_manager.js
function resetFilters() {
    window.location.href = document.getElementById('reset-url').dataset.url;
}

function editProduct(id, name, description, price, category, inStock) {
    document.getElementById('product_id').value = id;
    document.getElementById('name').value = name;
    document.getElementById('description').value = description;
    document.getElementById('price').value = price;
    document.getElementById('category').value = category;
    document.getElementById('in_stock').checked = inStock === 'True';

    document.querySelector('button[name="create"]').classList.add('hidden');
    document.getElementById('update-btn').classList.remove('hidden');
    document.getElementById('cancel-btn').classList.remove('hidden');

    // Scroll to form
    document.getElementById('product-form').scrollIntoView({ behavior: 'smooth' });
}

function cancelEdit() {
    document.getElementById('product-form').reset();
    document.getElementById('product_id').value = '';

    document.querySelector('button[name="create"]').classList.remove('hidden');
    document.getElementById('update-btn').classList.add('hidden');
    document.getElementById('cancel-btn').classList.add('hidden');
}