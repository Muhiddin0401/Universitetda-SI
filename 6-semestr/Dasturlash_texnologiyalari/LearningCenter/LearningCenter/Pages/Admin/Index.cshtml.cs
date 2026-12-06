using LearningCenter.Data;
using LearningCenter.Models;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.RazorPages;
using Microsoft.EntityFrameworkCore;

namespace LearningCenter.Pages.Admin;

[Authorize(Roles = "Admin")]
public class IndexModel : PageModel
{
    private readonly AppDbContext _context;

    public IndexModel(AppDbContext context)
    {
        _context = context;
    }

    public int TotalUsers { get; set; }
    public int TotalCourses { get; set; }
    public int TotalEnrollments { get; set; }
    public decimal TotalRevenue { get; set; }
    public List<User> RecentUsers { get; set; } = new();
    public List<Course> Courses { get; set; } = new();

    public async Task OnGetAsync()
    {
        TotalUsers = await _context.Users.CountAsync();
        TotalCourses = await _context.Courses.CountAsync();
        TotalEnrollments = await _context.Enrollments.CountAsync();
        TotalRevenue = await _context.Payments
            .Where(p => p.Status == "Completed")
            .SumAsync(p => p.Amount);

        RecentUsers = await _context.Users
            .Include(u => u.Enrollments)
            .OrderByDescending(u => u.CreatedAt)
            .Take(5)
            .ToListAsync();

        Courses = await _context.Courses
            .Include(c => c.Enrollments)
            .OrderByDescending(c => c.CreatedAt)
            .ToListAsync();
    }
}