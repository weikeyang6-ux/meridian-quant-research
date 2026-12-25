const button = document.getElementById('copy')
const feedback = document.getElementById('feedback')
const address = document.querySelector('.email')
let clearFeedback
if (navigator.clipboard?.writeText) {
  button.hidden = false
  button.addEventListener('click', async () => {
    clearTimeout(clearFeedback)
    button.setAttribute('aria-busy', 'true')
    feedback.textContent = ''
    try {
      await navigator.clipboard.writeText(address.textContent)
      feedback.textContent = 'Copied'
      clearFeedback = setTimeout(() => { feedback.textContent = '' }, 2500)
    } catch {
      const selection = window.getSelection()
      if (selection) selection.selectAllChildren(address)
      feedback.textContent = 'Copy unavailable. Copy the address manually.'
    } finally {
      button.removeAttribute('aria-busy')
    }
  })
}
