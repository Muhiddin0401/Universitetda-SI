using LearningCenter.Data;
using LearningCenter.Models;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.RazorPages;
using Microsoft.EntityFrameworkCore;

namespace LearningCenter.Pages.Admin;

[Authorize(Roles = "Admin")]
public class CoursesModel : PageModel
{
    private readonly AppDbContext _context;

    public CoursesModel(AppDbContext context)
    {
        _context = context;
    }

    public List<Course> Courses { get; set; } = new();
    public string Message { get; set; } = "";

    public async Task OnGetAsync()
    {
        Courses = await _context.Courses
            .OrderByDescending(c => c.CreatedAt)
            .ToListAsync();
    }

    public async Task<IActionResult> OnPostAddAsync(
        string title, string description,
        string category, decimal price, int totalLessons)
    {
        var course = new Course
        {
            Title = title,
            Description = description,
            Category = category,
            Price = price,
            TotalLessons = totalLessons,
            IsActive = true,
            CreatedAt = new DateTime(2025, 1, 1)
        };

        _context.Courses.Add(course);
        await _context.SaveChangesAsync();

        Message = $"'{title}' kursi muvaffaqiyatli qo'shildi!";
        Courses = await _context.Courses.OrderByDescending(c => c.CreatedAt).ToListAsync();
        return Page();
    }

    public async Task<IActionResult> OnPostDeleteAsync(int id)
    {
        var course = await _context.Courses.FindAsync(id);
        if (course != null)
        {
            _context.Courses.Remove(course);
            await _context.SaveChangesAsync();
            Message = "Kurs o'chirildi!";
        }

        Courses = await _context.Courses.OrderByDescending(c => c.CreatedAt).ToListAsync();
        return Page();
    }
}