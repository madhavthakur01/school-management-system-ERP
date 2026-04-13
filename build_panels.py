import os

workspace_dir = r"c:\Users\admin\Desktop\SRM\SRM"

def generate_html(title, brand_text, role, profile_img, sidebar_html, main_content):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SRM Public School | {title}</title>

    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    <link rel="stylesheet" href="css/admin-style.css">
</head>
<body>

    <div id="wrapper">
        <!-- Sidebar -->
        <ul class="navbar-nav bg-gradient-primary sidebar" id="sidebar">
            <a class="sidebar-brand font-heritage" href="#">
                <div class="sidebar-brand-icon p-3">
                    <i class="fas fa-shield-alt" style="color: var(--admin-gold);"></i>
                </div>
                <div class="sidebar-brand-text">{brand_text}</div>
            </a>
            <div class="sidebar-heading">Menu</div>
{sidebar_html}
            <div class="sidebar-heading mt-4">System</div>
            <li class="nav-item">
                <a class="nav-link" href="index.html">
                    <i class="fas fa-fw fa-sign-out-alt"></i>
                    <span>Logout</span>
                </a>
            </li>
        </ul>

        <div id="content-wrapper" class="d-flex flex-column">
            <div id="content">
                <!-- Topbar -->
                <nav class="navbar navbar-expand topbar mb-4 static-top">
                    <button id="sidebarToggleTop" class="btn btn-link d-md-none rounded-circle me-3 shadow-none">
                        <i class="fa fa-bars"></i>
                    </button>

                    <form class="d-none d-sm-inline-block form-inline me-auto ms-md-3 my-2 my-md-0 mw-100 bg-light rounded" style="width: 300px;">
                        <div class="input-group">
                            <input type="text" class="form-control bg-transparent border-0 small shadow-none" placeholder="Search..." aria-label="Search">
                            <button class="btn border-0 text-muted shadow-none" type="button">
                                <i class="fas fa-search fa-sm"></i>
                            </button>
                        </div>
                    </form>

                    <ul class="navbar-nav ms-auto align-items-center">
                        <li class="nav-item dropdown">
                            <a class="nav-link dropdown-toggle d-flex align-items-center text-decoration-none" href="#" data-bs-toggle="dropdown">
                                <span class="me-2 d-none d-lg-inline fw-bold" style="color: var(--admin-dark);">{role}</span>
                                <img class="profile-img" src="{profile_img}" alt="Profile">
                            </a>
                        </li>
                    </ul>
                </nav>

                <div class="container-fluid">
{main_content}
                </div>
            </div>

            <footer class="sticky-footer bg-white mt-auto py-3 border-top">
                <div class="container my-auto">
                    <div class="copyright text-center my-auto small text-muted">
                        <span>Copyright &copy; SRM Public School 2026</span>
                    </div>
                </div>
            </footer>
        </div>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    <script src="JS/admin-script.js"></script>
</body>
</html>
"""

# -----------------
# 1. Student Panel
# -----------------
student_sidebar = """
            <li class="nav-item active"><a class="nav-link" href="#"><i class="fas fa-fw fa-tachometer-alt"></i><span>Dashboard</span></a></li>
            <li class="nav-item"><a class="nav-link" href="#"><i class="fas fa-fw fa-user"></i><span>My Profile</span></a></li>
            <li class="nav-item"><a class="nav-link" href="#"><i class="fas fa-fw fa-calendar-check"></i><span>Attendance</span></a></li>
            <li class="nav-item"><a class="nav-link" href="#"><i class="fas fa-fw fa-table"></i><span>Timetable</span></a></li>
            <li class="nav-item"><a class="nav-link" href="#"><i class="fas fa-fw fa-book"></i><span>Assignments</span></a></li>
            <li class="nav-item"><a class="nav-link" href="#"><i class="fas fa-fw fa-award"></i><span>Exam Results</span></a></li>
"""
student_content = """
                    <div class="d-sm-flex align-items-center justify-content-between mb-4">
                        <h1 class="page-title mb-0">Student Dashboard</h1>
                        <span class="badge bg-success p-2">Academic Year 2026-27</span>
                    </div>

                    <div class="row g-4 mb-4">
                        <div class="col-xl-3 col-md-6">
                            <div class="admin-card border-left-info h-100 p-4">
                                <div class="row no-gutters align-items-center">
                                    <div class="col me-2">
                                        <div class="card-title-small mb-1">Attendance</div>
                                        <div class="card-value">92%</div>
                                    </div>
                                    <div class="col-auto">
                                        <i class="fas fa-calendar-check fa-2x text-info opacity-50"></i>
                                    </div>
                                </div>
                            </div>
                        </div>
                        <div class="col-xl-3 col-md-6">
                            <div class="admin-card border-left-warning h-100 p-4">
                                <div class="row no-gutters align-items-center">
                                    <div class="col me-2">
                                        <div class="card-title-small mb-1">Pending Assignments</div>
                                        <div class="card-value text-warning">2</div>
                                    </div>
                                    <div class="col-auto">
                                        <i class="fas fa-book-open fa-2x text-warning opacity-50"></i>
                                    </div>
                                </div>
                            </div>
                        </div>
                        <div class="col-xl-6 col-md-12">
                            <div class="admin-card border-left-gold h-100 p-4">
                                <div class="row no-gutters align-items-center">
                                    <div class="col me-2">
                                        <div class="card-title-small mb-1">Upcoming Exam</div>
                                        <div class="fs-5 fw-bold" style="color: var(--admin-dark);">Mathematics Mid-Term</div>
                                        <div class="text-muted small">15 April 2026 | Room 402</div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div class="row g-4">
                        <div class="col-lg-8">
                            <div class="admin-card mb-4 h-100 overflow-hidden">
                                <div class="card-header-premium">Recent Assignments</div>
                                <div class="table-responsive">
                                    <table class="table table-custom mb-0">
                                        <thead>
                                            <tr>
                                                <th>Subject</th>
                                                <th>Title</th>
                                                <th>Due Date</th>
                                                <th>Status</th>
                                            </tr>
                                        </thead>
                                        <tbody>
                                            <tr>
                                                <td class="fw-bold">Science</td>
                                                <td>Physics Chapter 4 notes</td>
                                                <td>10 Apr 2026</td>
                                                <td><span class="badge-status badge-pending">Pending</span></td>
                                            </tr>
                                            <tr>
                                                <td class="fw-bold">English</td>
                                                <td>Essay Submission</td>
                                                <td>08 Apr 2026</td>
                                                <td><span class="badge-status badge-admitted">Submitted</span></td>
                                            </tr>
                                        </tbody>
                                    </table>
                                </div>
                            </div>
                        </div>
                        <div class="col-lg-4">
                            <div class="admin-card mb-4 h-100 overflow-hidden">
                                <div class="card-header-premium" style="background-color: var(--admin-gold);">Notice Board</div>
                                <ul class="list-group list-group-flush border-0">
                                    <li class="list-group-item p-3 border-bottom text-dark small fw-bold">Tomorrow is a holiday due to local festival.</li>
                                    <li class="list-group-item p-3 border-bottom text-dark small fw-bold">Library books must be returned by Friday.</li>
                                    <li class="list-group-item p-3 mt-1 text-center border-0"><a href="#" class="text-decoration-none">View All</a></li>
                                </ul>
                            </div>
                        </div>
                    </div>
"""

# -----------------
# 2. Parent Panel
# -----------------
parent_sidebar = """
            <li class="nav-item active"><a class="nav-link" href="#"><i class="fas fa-fw fa-tachometer-alt"></i><span>Dashboard</span></a></li>
            <li class="nav-item"><a class="nav-link" href="#"><i class="fas fa-fw fa-child"></i><span>Child Profile</span></a></li>
            <li class="nav-item"><a class="nav-link" href="#"><i class="fas fa-fw fa-chart-line"></i><span>Academic Report</span></a></li>
            <li class="nav-item"><a class="nav-link" href="#"><i class="fas fa-fw fa-rupee-sign"></i><span>Fee & Payments</span></a></li>
            <li class="nav-item"><a class="nav-link" href="#"><i class="fas fa-fw fa-bus"></i><span>Transport Tracking</span></a></li>
            <li class="nav-item"><a class="nav-link" href="#"><i class="fas fa-fw fa-comments"></i><span>Communication</span></a></li>
"""
parent_content = """
                    <div class="d-sm-flex align-items-center justify-content-between mb-4">
                        <h1 class="page-title mb-0">Parent Dashboard</h1>
                        <div class="dropdown">
                            <button class="btn border shadow-sm dropdown-toggle bg-white" type="button" data-bs-toggle="dropdown">
                                Child: Rohan Sharma (Class 10)
                            </button>
                            <ul class="dropdown-menu">
                                <li><a class="dropdown-item" href="#">Rohan Sharma</a></li>
                            </ul>
                        </div>
                    </div>

                    <div class="row g-4 mb-4">
                        <div class="col-xl-4 col-md-6">
                            <div class="admin-card border-left-danger h-100 p-4">
                                <div class="row no-gutters align-items-center">
                                    <div class="col me-2">
                                        <div class="card-title-small text-danger mb-1">Fee Due Installment</div>
                                        <div class="card-value text-danger">₹4,500</div>
                                        <p class="small text-muted mb-0 mt-1">Due on 15 April 2026</p>
                                    </div>
                                    <div class="col-auto">
                                        <button class="btn btn-sm text-white" style="background-color: var(--admin-gold);">Pay Now</button>
                                    </div>
                                </div>
                            </div>
                        </div>
                        <div class="col-xl-4 col-md-6">
                            <div class="admin-card border-left-success h-100 p-4">
                                <div class="row no-gutters align-items-center">
                                    <div class="col me-2">
                                        <div class="card-title-small mb-1">Weekly Attendance</div>
                                        <div class="card-value">5 / 5 Days</div>
                                        <p class="small text-success mb-0 mt-1">Excellent!</p>
                                    </div>
                                </div>
                            </div>
                        </div>
                        <div class="col-xl-4 col-md-12">
                            <div class="admin-card border-left-info h-100 p-4">
                                <div class="row no-gutters align-items-center">
                                    <div class="col me-2">
                                        <div class="card-title-small mb-1">Transport</div>
                                        <div class="card-value">Bus #12</div>
                                        <p class="small text-muted mb-0 mt-1">Status: Arrived at School Gate</p>
                                    </div>
                                    <div class="col-auto">
                                        <i class="fas fa-map-marker-alt fa-2x text-info opacity-50"></i>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div class="row g-4">
                        <div class="col-12">
                            <div class="admin-card overflow-hidden">
                                <div class="card-header-premium">Teacher's Feedback & Alerts</div>
                                <div class="table-responsive">
                                    <table class="table table-custom mb-0">
                                        <thead>
                                            <tr>
                                                <th>Date</th>
                                                <th>From</th>
                                                <th>Remarks</th>
                                                <th>Action</th>
                                            </tr>
                                        </thead>
                                        <tbody>
                                            <tr>
                                                <td>08 Apr 2026</td>
                                                <td class="fw-bold">Mr. Verma (Math)</td>
                                                <td>Rohan performed excellently in the recent quiz.</td>
                                                <td><button class="btn btn-sm btn-light border"><i class="fas fa-reply text-primary"></i></button></td>
                                            </tr>
                                            <tr>
                                                <td>01 Apr 2026</td>
                                                <td class="fw-bold">Mrs. Sharma (Class Tr.)</td>
                                                <td>Missing rough notebook during period.</td>
                                                <td><button class="btn btn-sm btn-light border"><i class="fas fa-reply text-primary"></i></button></td>
                                            </tr>
                                        </tbody>
                                    </table>
                                </div>
                            </div>
                        </div>
                    </div>
"""

# -----------------
# 3. Teacher Panel
# -----------------
teacher_sidebar = """
            <li class="nav-item active"><a class="nav-link" href="#"><i class="fas fa-fw fa-tachometer-alt"></i><span>Dashboard</span></a></li>
            <li class="nav-item"><a class="nav-link" href="#"><i class="fas fa-fw fa-chalkboard"></i><span>My Classes</span></a></li>
            <li class="nav-item"><a class="nav-link" href="#"><i class="fas fa-fw fa-user-check"></i><span>Mark Attendance</span></a></li>
            <li class="nav-item"><a class="nav-link" href="#"><i class="fas fa-fw fa-tasks"></i><span>Manage Assignments</span></a></li>
            <li class="nav-item"><a class="nav-link" href="#"><i class="fas fa-fw fa-columns"></i><span>Timetable</span></a></li>
            <li class="nav-item"><a class="nav-link" href="#"><i class="fas fa-fw fa-envelope"></i><span>Leave Application</span></a></li>
"""
teacher_content = """
                    <div class="d-sm-flex align-items-center justify-content-between mb-4">
                        <h1 class="page-title mb-0">Teacher Dashboard</h1>
                    </div>

                    <div class="row g-4 mb-4">
                        <div class="col-xl-4 col-md-6">
                            <div class="admin-card border-left-primary h-100 p-4">
                                <div class="row no-gutters align-items-center">
                                    <div class="col me-2">
                                        <div class="card-title-small mb-1">Today's Lectures</div>
                                        <div class="card-value">4</div>
                                        <p class="small text-muted mb-0 mt-1">Next: 10A Science at 10:30 AM</p>
                                    </div>
                                    <div class="col-auto">
                                        <i class="fas fa-clock fa-2x text-primary opacity-50"></i>
                                    </div>
                                </div>
                            </div>
                        </div>
                        <div class="col-xl-4 col-md-6">
                            <div class="admin-card border-left-warning h-100 p-4">
                                <div class="row no-gutters align-items-center">
                                    <div class="col me-2">
                                        <div class="card-title-small mb-1">Pending Exam Grading</div>
                                        <div class="card-value text-warning">45</div>
                                        <p class="small text-muted mb-0 mt-1">Class 9 Physics Midterm</p>
                                    </div>
                                </div>
                            </div>
                        </div>
                        <div class="col-xl-4 col-md-12">
                            <div class="admin-card border-left-success h-100 p-4">
                                <div class="row no-gutters align-items-center">
                                    <div class="col me-2">
                                        <div class="card-title-small mb-1">Leave Balance</div>
                                        <div class="card-value">6 Days</div>
                                    </div>
                                    <div class="col-auto">
                                        <button class="btn btn-sm btn-outline-success">Apply Leave</button>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div class="row g-4">
                        <div class="col-12">
                            <div class="admin-card overflow-hidden">
                                <div class="card-header-premium d-flex justify-content-between align-items-center">
                                    <h6 class="m-0">Today's Schedule</h6>
                                    <button class="btn btn-sm btn-light border py-0"><i class="fas fa-print"></i></button>
                                </div>
                                <div class="table-responsive">
                                    <table class="table table-custom mb-0">
                                        <thead>
                                            <tr>
                                                <th>Time</th>
                                                <th>Class</th>
                                                <th>Subject</th>
                                                <th>Room</th>
                                                <th>Action</th>
                                            </tr>
                                        </thead>
                                        <tbody>
                                            <tr>
                                                <td class="fw-bold">09:00 - 09:45</td>
                                                <td>Class 8B</td>
                                                <td>Physics</td>
                                                <td>Lab 2</td>
                                                <td><span class="badge-status badge-admitted">Completed</span></td>
                                            </tr>
                                            <tr>
                                                <td class="fw-bold">10:30 - 11:15</td>
                                                <td>Class 10A</td>
                                                <td>Science</td>
                                                <td>Room 101</td>
                                                <td><button class="btn btn-sm text-white border-0" style="background-color: var(--admin-gold);">Mark Attendance</button></td>
                                            </tr>
                                        </tbody>
                                    </table>
                                </div>
                            </div>
                        </div>
                    </div>
"""

with open(os.path.join(workspace_dir, "student-dashboard.html"), "w", encoding="utf-8") as f:
    f.write(generate_html("Student Portal", "SRM STUDENT", "Student User", "https://images.pexels.com/photos/1462630/pexels-photo-1462630.jpeg?auto=compress&cs=tinysrgb&w=150", student_sidebar, student_content))

with open(os.path.join(workspace_dir, "parent-dashboard.html"), "w", encoding="utf-8") as f:
    f.write(generate_html("Parent Portal", "SRM PARENT", "Parent User", "https://images.pexels.com/photos/1181686/pexels-photo-1181686.jpeg?auto=compress&cs=tinysrgb&w=150", parent_sidebar, parent_content))

with open(os.path.join(workspace_dir, "teacher-dashboard.html"), "w", encoding="utf-8") as f:
    f.write(generate_html("Teacher Portal", "SRM TEACHER", "Teacher User", "https://images.pexels.com/photos/3184398/pexels-photo-3184398.jpeg?auto=compress&cs=tinysrgb&w=150", teacher_sidebar, teacher_content))

print("Created 3 role-specific dashboards.")
