document.addEventListener('DOMContentLoaded', () => {
    const input = document.getElementById('id_tags_input');
    const container = document.getElementById('tags_container');
    let tags = [];

    function renderTags() {
        container.innerHTML = '';
        tags.forEach(tag => {
            const chip = document.createElement('span');
            chip.className = 'tag-chip';
            chip.textContent = tag;

            const remove = document.createElement('span');
            remove.className = 'remove';
            remove.textContent = '×';
            remove.onclick = () => {
                tags = tags.filter(t => t !== tag);
                renderTags();
            };

            chip.appendChild(remove);
            container.appendChild(chip);
        });

        // Actualizar el input hidden de new_tags
        document.getElementById('id_new_tags_hidden').value = tags.join(',');
    }

    input.addEventListener('keydown', function(e) {
        if (e.key === 'Enter') {
            e.preventDefault();
            const value = input.value.trim();
            if (value && !tags.includes(value)) {
                tags.push(value);
                renderTags();
            }
            input.value = '';
        }
    });
});
