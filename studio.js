(() => {
  'use strict';

  const form = document.querySelector('#project-form');
  const output = document.querySelector('#generated-prompt');
  const status = document.querySelector('#prompt-status');
  const copyButton = document.querySelector('#copy-prompt');
  const saveButton = document.querySelector('#download-prompt');
  document.querySelector('#generate-prompt').disabled = false;
  const scrollBehavior = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';

  function buildPrompt() {
    const data = new FormData(form);
    const value = (key) => String(data.get(key) || '').trim();
    const filenames = Array.from(form.elements.files.files, (file) => file.name);
    const formats = data.getAll('format');
    const lines = [
      'Help me create this school print project.',
      '',
      `Product: ${value('product')}`,
      `Project: ${value('idea')}`,
      `Finished size: ${value('dimensions') || 'Help me choose a finished size in inches or centimeters.'}`,
      `Where it will go: ${value('placement') || 'Help me choose a suitable placement.'}`,
      `Keep the same: ${value('preserve') || 'Keep the approved words, colors, and proportions of the attached artwork.'}`,
      `Printing details: ${value('printer') || 'We have not chosen a printer. Tell me what we still need to check.'}`,
      `Files needed: ${formats.length ? formats.join(', ') : 'Help me choose file types for editing and printing.'}`,
    ];
    if (filenames.length) {
      lines.push(`Artwork filenames to attach in this chat: ${filenames.join(', ')}`);
    } else {
      lines.push('Artwork: Ask whether I have approved artwork or want to start from an idea.');
    }
    lines.push(
      '',
      'Use these answers to plan the project. Ask for important missing details. Keep the artwork in its original proportions and explain your choices. Check the final files and tell me what we still need to confirm with the printer. If I attach the Merchandise Printer instructions, follow them.'
    );
    return lines.join('\n');
  }

  function generatePrompt() {
    output.value = buildPrompt();
    copyButton.disabled = false;
    saveButton.disabled = false;
    copyButton.textContent = 'Copy prompt';
    status.textContent = 'Ready. Copy this into your AI chat and attach your artwork.';
  }

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    generatePrompt();
    output.focus({ preventScroll: true });
    if (window.matchMedia('(max-width: 760px)').matches) {
      output.scrollIntoView({ behavior: scrollBehavior(), block: 'center' });
    }
  });

  form.addEventListener('input', () => {
    if (output.value) {
      copyButton.disabled = true;
      saveButton.disabled = true;
      status.textContent = 'Your answers have changed. Make the prompt again to include your edits.';
    }
  });

  form.addEventListener('change', (event) => {
    if (output.value) {
      copyButton.disabled = true;
      saveButton.disabled = true;
      status.textContent = 'Your answers have changed. Make the prompt again to include your edits.';
    }
    if (event.target.name !== 'product') return;
    const hints = {
      'T-shirt': ['e.g., 3½ inches wide', 'e.g., left chest'],
      'Tote bag': ['e.g., 9 inches wide', 'e.g., centered on the front'],
      'Sticker': ['e.g., 3 inches across', 'e.g., water bottles and laptops'],
      'Banner': ['e.g., 92 × 25 inches', 'e.g., front of a folding table'],
    };
    const [size, placement] = hints[event.target.value];
    form.elements.dimensions.placeholder = size;
    form.elements.placement.placeholder = placement;
  });

  copyButton.addEventListener('click', async () => {
    try {
      if (!navigator.clipboard?.writeText) throw new Error('Clipboard is unavailable');
      await navigator.clipboard.writeText(output.value);
      copyButton.textContent = 'Copied';
      status.textContent = 'Prompt copied. Paste it into your AI chat with your artwork.';
    } catch {
      output.focus();
      output.select();
      status.textContent = 'The prompt is selected. Use your device’s Copy command, then paste it into your AI chat.';
    }
  });

  saveButton.addEventListener('click', () => {
    const url = URL.createObjectURL(new Blob([output.value], { type: 'text/plain;charset=utf-8' }));
    const link = document.createElement('a');
    link.href = url;
    link.download = 'student-print-project.txt';
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    status.textContent = 'Your prompt text file is ready. Attach your artwork in the AI chat.';
  });

  document.querySelector('#use-example').addEventListener('click', () => {
    form.querySelector('input[name="product"][value="Banner"]').checked = true;
    form.elements.idea.value = 'Adapt our approved outdoor banner into a matching table-front version. Reposition the artwork for the wider shape and keep the lettering readable.';
    form.elements.dimensions.value = '92 × 25 inches, full finished size';
    form.elements.placement.value = 'The front of a 95.3-inch-wide folding table. The top surface is 29.1 inches above the floor and 1.5 inches thick. Hang immediately below the tabletop.';
    form.elements.preserve.value = 'The students’ Matador Made crest, royal blue and gold, approved lettering, and Empowering Young Entrepreneurs tagline.';
    form.elements.printer.value = 'No printer selected. Prepare RGB artwork with a labeled ⅛-inch bleed alternate. Confirm attachment and final printer specifications before production.';
    form.elements.files.value = '';
    generatePrompt();
    document.querySelector('#project').scrollIntoView({ behavior: scrollBehavior(), block: 'start' });
    form.elements.idea.focus({ preventScroll: true });
    status.textContent = 'Banner example loaded. Change the answers for your project, then make a new prompt.';
  });
})();
