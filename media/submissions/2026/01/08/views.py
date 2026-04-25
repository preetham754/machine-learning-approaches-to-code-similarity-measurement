from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.http import HttpResponse
from django.utils import timezone
from datetime import datetime, timedelta
import csv
from .models import AuditLog
from blockchain_core.models import Block, BlockchainRecord
from accounts.models import CustomUser
from kyc_verification.models import KYCDocument
from credit_scoring.models import CreditScore
from smart_contracts.models import ConsentRecord
from institution_access.models import DataAccessLog

@staff_member_required
def log_list(request):
    """List all audit logs (admin only)"""
    action_type = request.GET.get('action_type', '')
    date_from = request.GET.get('date_from', '')
    
    logs = AuditLog.objects.all().select_related('user').order_by('-timestamp')
    
    if action_type:
        logs = logs.filter(action_type=action_type)
    
    if date_from:
        try:
            date_from_obj = datetime.strptime(date_from, '%Y-%m-%d').date()
            logs = logs.filter(timestamp__date__gte=date_from_obj)
        except ValueError:
            pass
    
    logs = logs[:100]  # Limit to latest 100
    
    context = {
        'logs': logs,
    }
    
    return render(request, 'audit_logs/log_list.html', context)

@login_required
def my_activity(request):
    """View user's own activity"""
    logs = AuditLog.objects.filter(
        user=request.user
    ).order_by('-timestamp')[:50]
    
    context = {
        'logs': logs,
    }
    
    return render(request, 'audit_logs/my_activity.html', context)

@login_required
def blockchain_status(request):
    """View blockchain status and validate"""
    from blockchain_core.services import BlockchainService
    
    blockchain_service = BlockchainService()
    
    # Get blockchain statistics
    total_blocks = Block.objects.count()
    blocks = Block.objects.order_by('-index')[:10]
    
    # Validate blockchain
    is_valid, validation_message = blockchain_service.validate_chain()
    
    # Get latest block
    latest_block = blockchain_service.get_latest_block()
    
    context = {
        'total_blocks': total_blocks,
        'blocks': blocks,
        'is_valid': is_valid,
        'validation_message': validation_message,
        'latest_block': latest_block,
    }
    
    return render(request, 'audit_logs/blockchain_status.html', context)

@staff_member_required
def compliance_report(request):
    """Generate compliance report"""
    # Date range
    today = timezone.now().date()
    date_from = today - timedelta(days=30)
    
    # Calculate statistics
    stats = {
        'total_users': CustomUser.objects.filter(
            created_at__date__gte=date_from
        ).count(),
        'kyc_submissions': AuditLog.objects.filter(
            action_type='kyc_submission',
            timestamp__date__gte=date_from
        ).count(),
        'kyc_verifications': AuditLog.objects.filter(
            action_type='kyc_verification',
            timestamp__date__gte=date_from
        ).count(),
        'credit_calculations': AuditLog.objects.filter(
            action_type='credit_score_calculation',
            timestamp__date__gte=date_from
        ).count(),
        'consent_grants': AuditLog.objects.filter(
            action_type='consent_grant',
            timestamp__date__gte=date_from
        ).count(),
        'data_accesses': DataAccessLog.objects.filter(
            accessed_at__date__gte=date_from
        ).count(),
        'blockchain_records': BlockchainRecord.objects.filter(
            created_at__date__gte=date_from
        ).count(),
    }
    
    context = {
        'stats': stats,
        'date_from': date_from,
        'today': today,
    }
    
    return render(request, 'audit_logs/compliance_report.html', context)

@staff_member_required
def export_logs(request):
    """Export audit logs to CSV"""
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="audit_logs.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['Timestamp', 'User', 'Action Type', 'Description', 'IP Address'])
    
    logs = AuditLog.objects.all().select_related('user').order_by('-timestamp')[:1000]
    
    for log in logs:
        writer.writerow([
            log.timestamp.strftime('%Y-%m-%d %H:%M:%S'),
            log.user.username if log.user else 'System',
            log.get_action_type_display(),
            log.description,
            log.ip_address or 'N/A',
        ])
    
    return response
