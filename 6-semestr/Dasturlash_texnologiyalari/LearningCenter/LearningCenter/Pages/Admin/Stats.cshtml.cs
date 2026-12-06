using LearningCenter.Data;
using LearningCenter.Models;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.RazorPages;
using Microsoft.EntityFrameworkCore;

namespace LearningCenter.Pages.Admin;

[Authorize(Roles = "Admin")]
public class StatsModel : PageModel
{
    private readonly AppDbContext _context;
    public StatsModel(AppDbContext context) => _context = context;

    // Filter
    public int SelectedYear { get; set; } = DateTime.Now.Year;
    public int SelectedMonth { get; set; } = DateTime.Now.Month;
    public string SelectedMonthName { get; set; } = "";

    // Umumiy
    public int TotalUsers { get; set; }
    public int TotalCourses { get; set; }
    public int TotalEnrollments { get; set; }
    public int ActiveLearners { get; set; }
    public decimal TotalRevenue { get; set; }

    // Tanlangan oy
    public int MonthNewUsers { get; set; }
    public int MonthNewEnrollments { get; set; }
    public int MonthCompleted { get; set; }
    public decimal MonthRevenue { get; set; }

    // Jadvallar
    public List<CourseStatRow> CourseStats { get; set; } = new();
    public List<PaymentRow> RecentPayments { get; set; } = new();
    public List<ActiveUserRow> ActiveUsers { get; set; } = new();
    public List<MonthlyRow> MonthlyData { get; set; } = new();

    public async Task OnGetAsync(int? year, int? month)
    {
        SelectedYear = year ?? DateTime.Now.Year;
        SelectedMonth = month ?? DateTime.Now.Month;
        SelectedMonthName = new DateTime(SelectedYear, SelectedMonth, 1)
            .ToString("MMMM yyyy");

        // === UMUMIY STATISTIKA ===
        TotalUsers = await _context.Users.CountAsync();
        TotalCourses = await _context.Courses.CountAsync();
        TotalEnrollments = await _context.Enrollments.CountAsync();
        ActiveLearners = await _context.Enrollments
            .Where(e => !e.IsCompleted)
            .Select(e => e.UserId)
            .Distinct()
            .CountAsync();
        TotalRevenue = await _context.Payments
            .Where(p => p.Status == "Completed")
            .SumAsync(p => (decimal?)p.Amount) ?? 0;

        // === TANLANGAN OY STATISTIKASI ===
        MonthNewUsers = await _context.Users
            .Where(u => u.CreatedAt.Year == SelectedYear &&
                        u.CreatedAt.Month == SelectedMonth)
            .CountAsync();

        MonthNewEnrollments = await _context.Enrollments
            .Where(e => e.EnrolledAt.Year == SelectedYear &&
                        e.EnrolledAt.Month == SelectedMonth)
            .CountAsync();

        MonthCompleted = await _context.Enrollments
            .Where(e => e.IsCompleted &&
                        e.EnrolledAt.Year == SelectedYear &&
                        e.EnrolledAt.Month == SelectedMonth)
            .CountAsync();

        MonthRevenue = await _context.Payments
            .Where(p => p.Status == "Completed" &&
                        p.PaidAt.Year == SelectedYear &&
                        p.PaidAt.Month == SelectedMonth)
            .SumAsync(p => (decimal?)p.Amount) ?? 0;

        // === KURS STATISTIKASI ===
        CourseStats = await _context.Courses
            .Select(c => new CourseStatRow
            {
                Title = c.Title,
                Category = c.Category,
                Price = c.Price,
                TotalEnrolled = c.Enrollments.Count,
                MonthEnrolled = c.Enrollments
                    .Count(e => e.EnrolledAt.Year == SelectedYear &&
                                e.EnrolledAt.Month == SelectedMonth),
                Completed = c.Enrollments.Count(e => e.IsCompleted),
                Active = c.Enrollments.Count(e => !e.IsCompleted)
            })
            .OrderByDescending(c => c.TotalEnrolled)
            .ToListAsync();

        // === SO'NGI TO'LOVLAR ===
        RecentPayments = await _context.Payments
            .Include(p => p.User)
            .Include(p => p.Course)
            .Where(p => p.PaidAt.Year == SelectedYear &&
                        p.PaidAt.Month == SelectedMonth)
            .OrderByDescending(p => p.PaidAt)
            .Take(10)
            .Select(p => new PaymentRow
            {
                UserName = p.User!.FullName,
                CourseName = p.Course!.Title,
                Amount = p.Amount,
                Status = p.Status,
                Date = p.PaidAt
            })
            .ToListAsync();

        // === FAOL O'QUVCHILAR ===
        ActiveUsers = await _context.Enrollments
            .Include(e => e.User)
            .Where(e => !e.IsCompleted)
            .GroupBy(e => new { e.UserId, e.User!.FullName, e.User.Email })
            .Select(g => new ActiveUserRow
            {
                FullName = g.Key.FullName,
                Email = g.Key.Email!,
                ActiveCourses = g.Count(),
                Progress = (int)g.Average(e => e.ProgressPercent)
            })
            .OrderByDescending(u => u.ActiveCourses)
            .Take(10)
            .ToListAsync();

        // === OYLIK DINAMIKA (oxirgi 6 oy) ===
        var months = Enumerable.Range(0, 6)
            .Select(i => DateTime.Now.AddMonths(-i))
            .OrderBy(d => d)
            .ToList();

        MonthlyData = new List<MonthlyRow>();
        foreach (var m in months)
        {
            var enrollments = await _context.Enrollments
                .CountAsync(e => e.EnrolledAt.Year == m.Year &&
                                 e.EnrolledAt.Month == m.Month);
            var revenue = await _context.Payments
                .Where(p => p.Status == "Completed" &&
                            p.PaidAt.Year == m.Year &&
                            p.PaidAt.Month == m.Month)
                .SumAsync(p => (decimal?)p.Amount) ?? 0;

            MonthlyData.Add(new MonthlyRow
            {
                MonthName = m.ToString("MMM"),
                Enrollments = enrollments,
                Revenue = revenue
            });
        }
    }
}

// Yordamchi klasslar
public class CourseStatRow
{
    public string Title { get; set; } = "";
    public string Category { get; set; } = "";
    public decimal Price { get; set; }
    public int TotalEnrolled { get; set; }
    public int MonthEnrolled { get; set; }
    public int Completed { get; set; }
    public int Active { get; set; }
}

public class PaymentRow
{
    public string UserName { get; set; } = "";
    public string CourseName { get; set; } = "";
    public decimal Amount { get; set; }
    public string Status { get; set; } = "";
    public DateTime Date { get; set; }
}

public class ActiveUserRow
{
    public string FullName { get; set; } = "";
    public string Email { get; set; } = "";
    public int ActiveCourses { get; set; }
    public int Progress { get; set; }
}

public class MonthlyRow
{
    public string MonthName { get; set; } = "";
    public int Enrollments { get; set; }
    public decimal Revenue { get; set; }
}