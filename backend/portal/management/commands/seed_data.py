from django.core.management.base import BaseCommand
from portal.models import User, Organization, Member


class Command(BaseCommand):
    help = 'Seeds the database with sample Organizations and Members for testing'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding database with sample data...')
        
        # Create Organization 1
        org1_user = User.objects.create_user(
            username='org1',
            password='org1pass123',
            email='org1@example.com',
            user_type='organization'
        )
        org1 = Organization.objects.create(
            user=org1_user,
            organization_name='Tech Solutions Inc.',
            contact_person='John Smith',
            phone_number='+1234567890',
            address='123 Tech Street, Bangalore, India'
        )
        self.stdout.write(self.style.SUCCESS(f'[OK] Created Organization: {org1.organization_name}'))
        
        # Create Organization 2
        org2_user = User.objects.create_user(
            username='org2',
            password='org2pass123',
            email='org2@example.com',
            user_type='organization'
        )
        org2 = Organization.objects.create(
            user=org2_user,
            organization_name='Digital Innovations Ltd.',
            contact_person='Jane Doe',
            phone_number='+0987654321',
            address='456 Innovation Street, Bangalore, India'
        )
        self.stdout.write(self.style.SUCCESS(f'[OK] Created Organization: {org2.organization_name}'))
        
        # Create Members for Organization 1
        member1_user = User.objects.create_user(
            username='member1',
            password='member1pass123',
            email='member1@example.com',
            user_type='member'
        )
        member1 = Member.objects.create(
            user=member1_user,
            organization=org1,
            full_name='Alice Johnson',
            phone_number='+1111111111',
            address='789 HSR, Bangalore, India'
        )
        self.stdout.write(self.style.SUCCESS(f'  [OK] Created Member: {member1.full_name} (Org: {org1.organization_name})'))
        
        member2_user = User.objects.create_user(
            username='member2',
            password='member2pass123',
            email='member2@example.com',
            user_type='member'
        )
        member2 = Member.objects.create(
            user=member2_user,
            organization=org1,
            full_name='Bob Williams',
            phone_number='+2222222222',
            address='321 Team Street, Bangalore, India'
        )
        self.stdout.write(self.style.SUCCESS(f'  [OK] Created Member: {member2.full_name} (Org: {org1.organization_name})'))
        
        # Create Members for Organization 2
        member3_user = User.objects.create_user(
            username='member3',
            password='member3pass123',
            email='member3@example.com',
            user_type='member'
        )
        member3 = Member.objects.create(
            user=member3_user,
            organization=org2,
            full_name='Charlie Brown',
            phone_number='+3333333333',
            address='654 Digital Road, Bangalore, India'
        )
        self.stdout.write(self.style.SUCCESS(f'  [OK] Created Member: {member3.full_name} (Org: {org2.organization_name})'))
        
        member4_user = User.objects.create_user(
            username='member4',
            password='member4pass123',
            email='member4@example.com',
            user_type='member'
        )
        member4 = Member.objects.create(
            user=member4_user,
            organization=org2,
            full_name='Diana Prince',
            phone_number='+4444444444',
            address='987 Innovation Plaza, Bangalore, India'
        )
        self.stdout.write(self.style.SUCCESS(f'  [OK] Created Member: {member4.full_name} (Org: {org2.organization_name})'))
        
        self.stdout.write(self.style.SUCCESS('\n[SUCCESS] Database seeding completed successfully!'))
        self.stdout.write('\nSample Credentials:')
        self.stdout.write('-' * 50)
        self.stdout.write('Organizations:')
        self.stdout.write('  - Username: org1, Password: org1pass123')
        self.stdout.write('  - Username: org2, Password: org2pass123')
        self.stdout.write('\nMembers (Organization 1):')
        self.stdout.write('  - Username: member1, Password: member1pass123')
        self.stdout.write('  - Username: member2, Password: member2pass123')
        self.stdout.write('\nMembers (Organization 2):')
        self.stdout.write('  - Username: member3, Password: member3pass123')
        self.stdout.write('  - Username: member4, Password: member4pass123')
        self.stdout.write('-' * 50)

