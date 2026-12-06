using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.RazorPages;

namespace LearningCenter.Pages;

public class ContactModel : PageModel
{
    public string? Message { get; set; }

    public void OnGet()
    {
    }

    public IActionResult OnPost(string name, string email, string message)
    {
        // Xabar muvaffaqiyatli qabul qilindi
        Message = $"Rahmat, {name}! Xabaringiz qabul qilindi.";
        return Page();
    }
}