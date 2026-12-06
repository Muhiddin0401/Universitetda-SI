using LearningCenter.Data;
using LearningCenter.Models;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.RazorPages;
using Microsoft.EntityFrameworkCore;

namespace LearningCenter.Pages;

public class CoursesModel : PageModel
{
    private readonly AppDbContext _context;
    private readonly UserManager<User> _userManager;

    public CoursesModel(AppDbContext context, UserManager<User> userManager)
    {
        _context = context;
        _userManager = userManager;
    }

    public List<Course> Courses { get; set; } = new();

    public List<int> EnrolledCourseIds { get; set; } = new();

    public async Task OnGetAsync()
    {
        Courses = await _context.Courses
            .Where(c => c.IsActive)
            .ToListAsync();

        var user = await _userManager.GetUserAsync(User);
        if (user != null)
        {
            EnrolledCourseIds = await _context.Enrollments
                .Where(e => e.UserId == user.Id)
                .Select(e => e.CourseId)
                .ToListAsync();
        }
    }

    public async Task<IActionResult> OnPostEnrollAsync(int courseId)
    {
        var user = await _userManager.GetUserAsync(User);
        if (user == null)
            return RedirectToPage("/Account/Login");

        var exists = await _context.Enrollments
            .AnyAsync(e => e.UserId == user.Id && e.CourseId == courseId);

        if (!exists)
        {
            var enrollment = new Enrollment
            {
                UserId = user.Id,
                CourseId = courseId,
                EnrolledAt = DateTime.Now,
                ProgressPercent = 0,
                IsCompleted = false,
                IsPaid = false
            };

            _context.Enrollments.Add(enrollment);
            await _context.SaveChangesAsync();
        }

        return RedirectToPage("/Dashboard/Index");
    }
}