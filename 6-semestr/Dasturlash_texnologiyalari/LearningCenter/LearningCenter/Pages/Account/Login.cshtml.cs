using LearningCenter.Models;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.RazorPages;

namespace LearningCenter.Pages.Account;

public class LoginModel : PageModel
{
    private readonly SignInManager<User> _signInManager;

    public LoginModel(SignInManager<User> signInManager)
    {
        _signInManager = signInManager;
    }

    public string ErrorMessage { get; set; } = "";

    public void OnGet() { }

    public async Task<IActionResult> OnPostAsync(string email, string password)
    {
        if (string.IsNullOrEmpty(email) || string.IsNullOrEmpty(password))
        {
            ErrorMessage = "Email va parolni kiriting!";
            return Page();
        }

        var result = await _signInManager.PasswordSignInAsync(
            email, password, isPersistent: false, lockoutOnFailure: false);

        if (result.Succeeded)
        {
            // Admin bo'lsa admin panelga, o'quvchi bo'lsa dashboardga
            var user = await _signInManager
                .UserManager.FindByEmailAsync(email);

            if (await _signInManager.UserManager.IsInRoleAsync(user!, "Admin"))
                return RedirectToPage("/Admin/Index");

            return RedirectToPage("/Dashboard/Index");
        }

        ErrorMessage = "Email yoki parol noto'g'ri!";
        return Page();
    }
}