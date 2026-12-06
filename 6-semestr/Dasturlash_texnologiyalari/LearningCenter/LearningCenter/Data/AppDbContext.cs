using LearningCenter.Models;
using Microsoft.AspNetCore.Identity.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore;

namespace LearningCenter.Data;

public class AppDbContext : IdentityDbContext<User>
{
    public AppDbContext(DbContextOptions<AppDbContext> options) : base(options) { }

    public DbSet<Course> Courses { get; set; }
    public DbSet<Enrollment> Enrollments { get; set; }
    public DbSet<Payment> Payments { get; set; }

    protected override void OnModelCreating(ModelBuilder builder)
    {
        base.OnModelCreating(builder);

        builder.Entity<Course>()
            .Property(c => c.Price)
            .HasColumnType("decimal(18,2)");

        builder.Entity<Payment>()
            .Property(p => p.Amount)
            .HasColumnType("decimal(18,2)");

        // Static sana — DateTime.Now EMAS!
        var staticDate = new DateTime(2025, 1, 1);

        builder.Entity<Course>().HasData(
            new Course { Id = 1, Title = "Web Dasturlash", Description = "HTML, CSS, JavaScript va zamonaviy freymvorklar", Category = "programming", Price = 499000, Rating = 4.8, TotalLessons = 120, IsActive = true, CreatedAt = staticDate },
            new Course { Id = 2, Title = "Python Dasturlash", Description = "Boshlang'ichdan professionallikkacha", Category = "programming", Price = 399000, Rating = 4.7, TotalLessons = 95, IsActive = true, CreatedAt = staticDate },
            new Course { Id = 3, Title = "UX/UI Dizayn", Description = "Figma, prototiplash va dizayn tamoyillari", Category = "design", Price = 449000, Rating = 4.9, TotalLessons = 85, IsActive = true, CreatedAt = staticDate },
            new Course { Id = 4, Title = "Digital Marketing", Description = "SEO, SMM va onlayn reklama strategiyalari", Category = "business", Price = 349000, Rating = 4.6, TotalLessons = 70, IsActive = true, CreatedAt = staticDate }
        );
    }
}