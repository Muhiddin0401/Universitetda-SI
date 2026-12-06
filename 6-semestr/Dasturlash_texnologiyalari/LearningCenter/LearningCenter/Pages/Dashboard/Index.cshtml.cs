using LearningCenter.Data;
using LearningCenter.Models;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.RazorPages;
using Microsoft.EntityFrameworkCore;

namespace LearningCenter.Pages.Dashboard;

[Authorize]
public class IndexModel : PageModel
{
    private readonly UserManager<User> _userManager;
    private readonly AppDbContext _context;

    public IndexModel(UserManager<User> userManager, AppDbContext context)
    {
        _userManager = userManager;
        _context = context;
    }

    public string FullName { get; set; } = "";
    public int TotalEnrollments { get; set; }
    public int CompletedCourses { get; set; }
    public int InProgressCourses { get; set; }
    public int Certificates { get; set; }
    public List<Enrollment> Enrollments { get; set; } = new();

    public async Task<IActionResult> OnGetAsync()
    {
        var user = await _userManager.GetUserAsync(User);
        if (user == null) return RedirectToPage("/Account/Login");

        FullName = user.FullName;

        Enrollments = await _context.Enrollments
            .Include(e => e.Course)
            .Where(e => e.UserId == user.Id)
            .ToListAsync();

        TotalEnrollments = Enrollments.Count;
        CompletedCourses = Enrollments.Count(e => e.IsCompleted);
        InProgressCourses = Enrollments.Count(e => !e.IsCompleted);
        Certificates = CompletedCourses;

        return Page();
    }
}